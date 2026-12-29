#!/usr/bin/env bash
# Public Plugin, Private Overlay resolver (https://github.com/danielrosehill/Public-Plugin-Private-Overlay).
# Finds this plugin's data folder (config.json, stock.csv).
#
#   overlay-paths.sh          data folder and the rule that picked it
#   overlay-paths.sh dir      data folder only
#
# Resolution order (first match wins):
#   1. $SMALL_HARDWARE_PROCUREMENT_HOME
#   2. $PLUGIN_DATA_OVERRIDE (userConfig data_dir)
#   3. $CLAUDE_USER_DATA/small-hardware-procurement
#   4. ~/.claude-user-data/small-hardware-procurement                        if ~/.claude-user-data exists
#   5. ${XDG_DATA_HOME:-~/.local/share}/claude-plugins/small-hardware-procurement   if that root exists
#   6. ~/.claude-user-data/small-hardware-procurement                        default
set -euo pipefail

NAME=small-hardware-procurement
HOME_VAR=SMALL_HARDWARE_PROCUREMENT_HOME
XDG_ROOT="${XDG_DATA_HOME:-$HOME/.local/share}/claude-plugins"

if [[ -n "${!HOME_VAR:-}" ]]; then
  DIR="${!HOME_VAR}"; RULE="$HOME_VAR"
elif [[ -n "${PLUGIN_DATA_OVERRIDE:-}" && "${PLUGIN_DATA_OVERRIDE}" != '${user_config.data_dir}' ]]; then
  DIR="$PLUGIN_DATA_OVERRIDE"; RULE="userConfig data_dir"
elif [[ -n "${CLAUDE_USER_DATA:-}" ]]; then
  DIR="$CLAUDE_USER_DATA/$NAME"; RULE="CLAUDE_USER_DATA"
elif [[ -d "$HOME/.claude-user-data" ]]; then
  DIR="$HOME/.claude-user-data/$NAME"; RULE="existing ~/.claude-user-data"
elif [[ -d "$XDG_ROOT" ]]; then
  DIR="$XDG_ROOT/$NAME"; RULE="existing $XDG_ROOT"
else
  DIR="$HOME/.claude-user-data/$NAME"; RULE="default"
fi

case "${1:-}" in
  dir) echo "$DIR" ;;
  "") echo "data_dir: $DIR"; echo "rule: $RULE"; [[ -f "$DIR/config.json" ]] && echo "config: present" || echo "config: missing (run setup)" ;;
  *) echo "usage: $0 [dir]" >&2; exit 2 ;;
esac
