---
name: update-stock-levels
description: Write estimated fastener quantities, fill levels and suggested par levels back to the inventory system or stock CSV.
---

# Write stock levels back

Saves the result of `photo-stock-check`, a hand count or a delivery, so the figures last.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

## Steps

1. Take the new figures. Each needs an inventory record id. Leave out anything matched by guesswork.
2. Read the current value of every record you are about to change.
3. Show one table: item, current, new, basis (photo estimate, counted, bought). Wait for a yes.
   - An estimate never replaces a newer hand count without the user agreeing to that line.
   - For a range, write the low end, so stock is not overstated. Where there is only a level, write the level and
     leave the quantity alone.
4. Write in batches with the inventory's bulk tool if it has one. Mark estimates as estimates, with the date,
   in the notes field if there is no better place.
5. Read back every changed record and compare. Report failures by item.

## Par levels

Suggest these only when asked, or when a record has none and the user wants them. Par is the quantity to refill to.
Start from use: what one typical project takes, times the projects expected between orders. With no history, use
50 for small screws, nuts and washers, 20 for long or thick screws, 10 for heavy anchors, and call them starting
guesses. Par needs the same yes as quantities.

## Data storage

Writes to the inventory in the config, or to `stock.csv` in the data folder. Copy `stock.csv` to
`stock.csv.bak` before changing it.
