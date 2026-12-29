#!/usr/bin/env python3
"""Turn a buy list (JSON) into a sectioned PDF and/or CSV.

  buy_list.py list.json --pdf out.pdf --csv out.csv [--paper a4]

Standard library only; the PDF needs `typst` on PATH. Input format: examples/buy-list.json.
Exit codes: 0 done, 1 bad input or render failure, 2 usage.
"""
import argparse, csv, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

SECTIONS = ["Machine screws and bolts", "Nuts", "Washers", "Threaded inserts and rivet nuts",
            "Self-tapping screws", "Self-drilling screws", "Wood screws", "Concrete screws",
            "Wall anchors", "Other"]
FIELDS = ["section", "part", "thread", "length_mm", "head", "drive", "material", "standard",
          "quantity", "unit", "local_name", "note"]


def number(v):
    m = re.search(r"\d+(?:\.\d+)?", str(v if v is not None else ""))
    return float(m.group()) if m else 0.0


def label(i):
    size = str(i["thread"])
    if i["length_mm"] != "":
        size = f"{size} x {i['length_mm']} mm" if size else f"{i['length_mm']} mm"
    return ", ".join(str(x) for x in
                     (i["part"], size, i["head"], i["drive"], i["material"], i["standard"]) if x)


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    items, errors, seen = [], [], {}
    for n, raw in enumerate(data.get("items") or [], 1):
        i = {f: ("" if raw.get(f) is None else raw.get(f)) for f in FIELDS}
        unknown = set(raw) - set(FIELDS)
        if unknown:
            errors.append(f"item {n}: unknown field(s) {', '.join(sorted(unknown))}")
        if not i["part"]:
            errors.append(f"item {n}: no part name")
        if i["section"] not in SECTIONS:
            errors.append(f"item {n}: section {i['section']!r} is not one of: {'; '.join(SECTIONS)}")
        q = i["quantity"]
        if isinstance(q, bool) or not isinstance(q, (int, float)) or q <= 0:
            errors.append(f"item {n}: quantity must be a number above 0")
        i["unit"] = i["unit"] or "pcs"
        i["label"] = label(i)
        key = (i["section"], i["label"].lower(), i["unit"])
        if key in seen:
            errors.append(f"item {n}: same part as item {seen[key]}; merge them")
        seen.setdefault(key, n)
        items.append(i)
    if not items:
        errors.append("the list has no items")
    if errors:
        sys.exit("\n".join(errors))
    items.sort(key=lambda i: (SECTIONS.index(i["section"]), str(i["part"]).lower(),
                              number(i["thread"]), str(i["thread"]), str(i["head"]),
                              number(i["length_mm"])))
    return data, items


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("list")
    ap.add_argument("--pdf")
    ap.add_argument("--csv")
    ap.add_argument("--paper", default="a4", help="typst paper name: a4, us-letter ...")
    a = ap.parse_args()
    if not (a.pdf or a.csv):
        ap.error("give --pdf, --csv or both")
    data, items = load(a.list)
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(items)
        print(f"csv: {a.csv} ({len(items)} lines)")
    if a.pdf:
        if not shutil.which("typst"):
            sys.exit("typst is not installed; use --csv, or install it from https://typst.app")
        doc = {k: str(data.get(k) or "") for k in ("title", "date", "store", "notes")}
        doc["title"] = doc["title"] or "Hardware buy list"
        doc["line_count"] = len(items)
        doc["checks"] = [str(c) for c in data.get("checks") or []]
        doc["sections"] = [{"name": s, "items": [i for i in items if i["section"] == s]}
                           for s in SECTIONS if any(i["section"] == s for i in items)]
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            (t / "list.json").write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
            shutil.copy(Path(__file__).resolve().parent.parent / "templates/buy-list.typ", t)
            r = subprocess.run(["typst", "compile", "--root", str(t), "--input", "data=list.json",
                                "--input", f"paper={a.paper}", str(t / "buy-list.typ"),
                                str(Path(a.pdf).resolve())], capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stderr)
        print(f"pdf: {a.pdf} ({len(items)} lines)")


if __name__ == "__main__":
    main()
