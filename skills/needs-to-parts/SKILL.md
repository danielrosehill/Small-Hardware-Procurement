---
name: needs-to-parts
description: Turn a spoken or written account of hardware frustrations or upcoming projects into exact fasteners, sizes and quantities.
---

# From needs to a parts list

The user narrates: "I'm always short of those washers, I think they're M5, this wide. I want bolts to match.
And some hex heads for mounting heavy fixtures." Return parts a shop can pick.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
cat "$DATA/config.json"
```

If there is no config, run `setup` first, or carry on with what the user tells you and say which defaults you assumed.

Read `${CLAUDE_PLUGIN_ROOT}/reference/choosing-parts.md` before choosing anything.

## Steps

1. Split the account into separate needs. Keep the user's words beside each one.
2. Identify described parts from their measurements with `${CLAUDE_PLUGIN_ROOT}/reference/metric-sizes.json`.
   State the match and how sure it is. If the user's guess and the measurement disagree, say so.
3. For each project, work out the whole fixing: screw, nut, washers, anchor and the drill size for the hole.
   Take wall types from the config.
4. Pick two to four sizes per need, not a full range. Settle all five attributes, using the config defaults.
5. Complete the set: matching nuts and washers for every machine screw.
6. Check the inventory and remove what is already there in enough quantity.
7. Set quantities: what the project uses plus about 20% spare, rounded up to a normal pack or the shop's minimum.
8. Ask only questions that change the part, all in one message. Otherwise choose, and note the assumption.
9. Show the list grouped by need, then offer `buy-list`.

## Notes

For heavy or safety-critical fixings, use the anchor maker's stated load and cite it. If you cannot find it,
put the line under `checks` for the salesperson and do not estimate a load.
