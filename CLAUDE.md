# Small-Hardware-Procurement

Public plugin (`small-hardware-procurement`) for buying and stocking fasteners and other small parts. Created
2026-12-29 from a voice note, which is the source of truth for scope:
`context/voice-notes/2026-12-29-small-hardware-procurement/transcript-clean.md`.

- `skills/*/SKILL.md`: seven skills. `buy-list` is where the others end.
- `scripts/buy_list.py`: JSON to PDF (Typst, `templates/buy-list.typ`) and CSV. Input format: `examples/buy-list.json`.
- `scripts/overlay-paths.sh`: finds the user's data folder.
- `reference/metric-sizes.json`: dimensions, with sources. `reference/choosing-parts.md`: selection rules.

Rules:

- Public repo: no personal inventory, addresses or private server names in skills. Those go in the user's data folder.
- Never edit `transcript-raw.txt`.
- Any new dimension needs a source in `metric-sizes.json`.
- Skill descriptions stay at 140 characters or fewer.
- Section names live in `SECTIONS` in `buy_list.py` and are repeated in `skills/buy-list/SKILL.md`; change both.
- Photo counts are ballpark by design (the note says so). Do not add a counting model without being asked.
- Release tier: small (`v1.0` style tags). No tag cut yet.

Test: `python3 scripts/buy_list.py examples/buy-list.json --pdf /tmp/l.pdf --csv /tmp/l.csv`
