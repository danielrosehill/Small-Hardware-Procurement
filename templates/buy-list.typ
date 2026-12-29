// Rendered by scripts/buy_list.py, which sorts the items into sections first.
#let d = json(sys.inputs.data)
#set page(paper: sys.inputs.at("paper", default: "a4"), margin: 1.6cm,
  footer: context align(center, text(8pt)[#d.title · page #counter(page).display("1 / 1", both: true)]))
#set text(font: ("IBM Plex Sans", "Noto Sans", "Noto Sans Hebrew", "DejaVu Sans"), size: 10pt, fallback: true)
#text(18pt, weight: "bold")[#d.title]

#text(9pt, (d.date, d.store, str(d.line_count) + " lines").filter(x => x != "").join(" · "))
#if d.notes != "" [
  #v(2pt)
  #d.notes
]
#for s in d.sections {
  let loc = s.items.any(i => i.local_name != "")
  block(above: 14pt, below: 6pt, sticky: true, text(13pt, weight: "bold")[#s.name])
  table(
    columns: (16pt, 1fr, 62pt, 150pt),
    stroke: 0.5pt + luma(170),
    inset: 5pt,
    align: (center, left, right, left),
    table.header([], [*Part*], [*Quantity*], [*Notes*]),
    ..s.items.map(i => (
      box(width: 9pt, height: 9pt, stroke: 0.8pt),
      [#i.label#if loc and i.local_name != "" [ \ #text(9pt, i.local_name)]],
      [#i.quantity #i.unit],
      text(8.5pt, i.note),
    )).flatten()
  )
}
#if d.checks.len() > 0 [
  #block(above: 14pt, below: 6pt, sticky: true, text(13pt, weight: "bold")[Check in store])
  #for c in d.checks [- #c]
]
