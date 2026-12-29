---
name: buy-list
description: Make a printable hardware store buy list, PDF or CSV, grouped by part type and sorted by size with quantities.
---

# Buy list for the shop

One sheet to walk in with, for a salesperson to pick from or for self-service. All screws together, all
washers together, sizes ascending, a tick box on each line.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

## Steps

1. Collect lines from `gap-check`, `needs-to-parts`, `stock-up-order`, `photo-stock-check` or the user.
   Merge duplicates and add up their quantities.
2. Check each line is orderable: family, thread, head, length, material. Check that machine screws have nuts and washers on the
   list or in stock.
3. Write the list as JSON in the format of `${CLAUDE_PLUGIN_ROOT}/examples/buy-list.json`.
   - `section` must be one of: Machine screws and bolts; Nuts; Washers; Threaded inserts and rivet nuts;
     Self-tapping screws; Self-drilling screws; Wood screws; Concrete screws; Wall anchors; Other.
   - `local_name`: the part in the shop's language, when the config gives one other than the user's.
   - `checks`: things to confirm in person, such as "take the sample washer".
4. Render. The script sorts and groups:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/buy_list.py" list.json --pdf buy-list-YYYY-MM-DD.pdf --csv buy-list-YYYY-MM-DD.csv
   ```

   PDF by default; CSV when asked or for an online order. `--paper us-letter` for US paper.
5. Look at the PDF before handing it over: no cut-off text, right quantities, local names readable.
6. Give the file path, the line count and any open checks. Print or send it only if asked.

## Data storage

Files go to the config's `output_dir`, else the current folder.
