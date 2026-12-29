---
name: photo-stock-check
description: Estimate fill levels from photos of labelled parts drawers, flag low or empty ones, and build a buy list from them.
---

# Stock check from drawer photos

The user photographs each drawer every few months, often 100 to 200 photos, with the printed label in view.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

## Steps

1. Get the photos: a local folder, or the album named in the config through whatever photo tool is available
   (for Google Photos, the `google-photos` plugin). Work on copies in a scratch folder. Never edit or delete originals.
2. Make smaller copies, about 1600 px on the long side, if the originals are large. Go back to the original
   when a label is hard to read.
3. **Try five photos first.** Show the result and correct the approach before the rest.
4. Read the rest in batches of about 10. With subagents, give each its own batch and the same record format.
   For every photo record:
   `file, label, contents_match_label, level, quantity_low, quantity_high, confidence, note`
   - `level`: `empty`, `low` (under a quarter), `medium`, `high` (over three quarters).
   - Quantity is a ballpark range. Count only when the pieces are few and separate. A heap of small screws
     gets a level and no number.
5. Check coverage: every photo has a record; list unreadable labels, duplicates of a drawer, and drawers known to
   the inventory that have no photo. A missing photo is not an empty drawer.
6. Flag drawers whose contents do not match the label.
7. Match each label to an inventory record. Report no match or several matches; do not guess.
8. Buy `empty` and `low` drawers, up to par if known, else enough to refill to roughly three quarters. Leave
   low-confidence drawers for the user to look at.
9. Offer `buy-list` for the purchases and `update-stock-levels` to save the estimates.

## Data storage

Save the records as `stock-check-YYYY-MM-DD.csv` in the config's `output_dir`.

## Notes

Dedicated counting models exist but are not used: a level is enough to decide whether to buy.
Batches of photos cost tokens; tell the user the photo count before the full run.
