---
name: stock-up-order
description: Plan one covering order of fasteners across thread sizes, head types and lengths, so the next order is months away.
---

# Plan a covering order

One order every few months from a fastener distributor, covering the sizes and types the user works with.
The difficulty is the number of combinations of thread, head and length. The job is to cut them down.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

Read `${CLAUDE_PLUGIN_ROOT}/reference/choosing-parts.md` first.

## Steps

1. Settle the scope: families wanted, the kind of work, budget if any, and free drawers.
2. For each family fix **one** default head, drive and material. Add a second only for a named use, such as
   hex heads for heavy mounting or countersunk for flush work.
3. Choose threads from the work and the current stock. Usual home core: M3 to M6, with M8 for heavy fixtures.
   Treat M10 and up as project purchases unless the user has a repeated use.
4. Choose three to five lengths per thread, spaced wider as they get longer (10, 16, 25, 40, 60).
   Skip a length when the next one up would do the same job.
5. Draw the grid, thread by length, marking *in stock*, *buy* and *skip*. This is what the user reviews.
6. Add nuts and washers for each thread. Normal washers for all; large washers for M5 to M8 if the user fixes
   into wood or thin sheet.
7. Quantities: more of small, short and often-used sizes, fewer of long and thick ones. Use the shop's pack sizes or
   minimums when known.
8. Suggest a drawer plan: one thread per row, lengths ascending, nuts and washers at the end of the row. Double
   up neighbouring long lengths first when drawers run out.
9. Show the grid and the line count, take edits, then run `buy-list`.

## Notes

- Kits cover many sizes cheaply but run out unevenly. Prefer loose stock for sizes already used up once.
- Plans the order only. Prices, sellers and placing it belong to a shopping or procurement plugin.
