# Small Hardware Procurement

Agent skills that keep a home stock of screws, nuts, washers and wall anchors complete, so a project does not
stop for a trip to the hardware store. They find what is missing, work out the exact parts, and produce one
organised list to buy from.

**Status (2026-12-29):** 0.1.0, first version. The PDF and CSV script is tested. The skills have not yet been
used on a real inventory or a real set of drawer photos.

## Skills

| Skill | What it does |
|---|---|
| `gap-check` | Reads your inventory and suggests missing sizes, such as M8 and M10 washers when you hold M4 to M6 |
| `needs-to-parts` | Turns a spoken account of frustrations or projects into exact parts and quantities |
| `stock-up-order` | Plans one covering order across thread, head and length without buying every combination |
| `photo-stock-check` | Estimates fill levels from photos of labelled drawers and flags low or empty ones |
| `update-stock-levels` | Writes estimated quantities and suggested par levels back to the inventory, after you approve them |
| `buy-list` | Makes the list to take to the shop: PDF or CSV, grouped by part type, sorted by size |
| `setup` | Records your inventory source, drawers, default materials and shops |

## Install

```
/plugin marketplace add danielrosehill/Claude-Code-Plugins
/plugin install small-hardware-procurement@danielrosehill
```

Then ask for `setup`. The inventory can be any system your agent has tools for, a CSV file, or nothing.
PDFs need [Typst](https://typst.app); CSV output needs only Python 3.

## Buy list script

```bash
python3 scripts/buy_list.py examples/buy-list.json --pdf buy-list.pdf --csv buy-list.csv
```

## Your data

Settings and `stock.csv` stay in a data folder outside the plugin, by default
`~/.claude-user-data/small-hardware-procurement/`. `scripts/overlay-paths.sh` shows which folder is in use.

## Project brief

This plugin was specified in a voice note recorded on 2026-12-29:
[audio](context/voice-notes/2026-12-29-small-hardware-procurement/voice-note.mp3) ·
[cleaned transcript](context/voice-notes/2026-12-29-small-hardware-procurement/transcript-clean.md) ·
[raw transcript](context/voice-notes/2026-12-29-small-hardware-procurement/transcript-raw.txt)

## Related plugins

- `procurement-tools`: specification checks, sellers and quotes for a single purchase
- `hardware-spec-assembly`: parts lists for electronics projects
- `google-photos`: getting drawer photos out of an album

## License

MIT
