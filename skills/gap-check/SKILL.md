---
name: gap-check
description: Check the inventory for missing sizes of screws, nuts, washers and anchors, and suggest what rounds out the collection.
---

# Find gaps in the collection

Example: stock has M4, M5 and M6 washers, so suggest M8 and M10.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

## Steps

1. Read every fastener record from the inventory source. Search by family (screw, bolt, nut, washer, anchor,
   rivet nut) **and** by thread, since names vary. If a search that should hit comes back empty, check the
   connection before calling it a gap.
2. Normalise each record to family, thread, head, length, material, quantity. List records you could not
   parse; do not drop them.
3. Lay out one grid per family: thread by length for screws, thread only for nuts and washers.
4. Look for, in this order:
   - **Broken sets**: a screw thread with no matching nut or washer, or far fewer of them.
   - **Holes in a run**: M4 and M6 but no M5; 20 and 30 mm but no 25.
   - **Next sizes**: one step past either end, only where the user's work could use it.
   - **Low lines**: quantity under par, or level low or empty.
5. Rank as *need* (broken set, empty), *useful* (hole in a run) and *optional* (next size). Give each a
   one-line reason. Do not suggest every size that exists.
6. Compare the number of new lines with free drawers in the config. If they do not fit, say which to double up.
7. Show the gaps as a table and offer `buy-list` for the ones the user keeps.

Matching data: `${CLAUDE_PLUGIN_ROOT}/reference/metric-sizes.json`. Rules:
`${CLAUDE_PLUGIN_ROOT}/reference/choosing-parts.md`.

## Notes

Read-only. An inventory with no quantities can show missing sizes but not low stock; say so.
