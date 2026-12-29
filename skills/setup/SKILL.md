---
name: setup
description: Set up small-hardware-procurement - inventory source, parts drawers, default materials, shops and paper size. Run once.
---

# Set up

Ask only for what you cannot find out, in one message. Everything has a default.

```bash
DATA=$(CLAUDE_PLUGIN_DATA="${CLAUDE_PLUGIN_DATA}" PLUGIN_DATA_OVERRIDE="${user_config.data_dir}" bash "${CLAUDE_PLUGIN_ROOT}/scripts/overlay-paths.sh" dir)
mkdir -p "$DATA"; cat "$DATA/config.json" 2>/dev/null
```

If `~/.config/plugin-data.env` is missing and the `public-private-overlay` plugin is available, offer its
`data-pattern` skill once.

## Write `$DATA/config.json`

```json
{
  "inventory": {"type": "mcp", "how": "which server and tools read, search and update items"},
  "drawers": [{"unit": "Bin 1", "drawers": 64, "free": 0, "holds": "concrete screws, nuts, machine screws"}],
  "defaults": {"system": "metric", "material": "zinc-plated steel", "head": {}, "drive": {}},
  "walls": "",
  "shops": [{"name": "", "type": "distributor", "min_quantity": null, "language": "en"}],
  "output_dir": "~/Documents/hardware-lists",
  "paper": "a4",
  "photos": "where drawer photos arrive: a folder or an album"
}
```

- `inventory.type` is `mcp` (any inventory system with tools), `csv`, or `none`.
- For `csv`, keep the stock in `$DATA/stock.csv` with the columns of
  `${CLAUDE_PLUGIN_ROOT}/examples/stock.csv`. Start from the header row only, never the example rows.
- For `mcp`, make one read call to prove it works, and record in `how` where quantity and par level live.
- `typst` is needed for PDFs. If it is missing, say so; CSV works without it.

## Data storage

Writes `config.json` and, for `csv`, `stock.csv`, both in the data folder.
