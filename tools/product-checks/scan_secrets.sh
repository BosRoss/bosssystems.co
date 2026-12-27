#!/usr/bin/env bash
# Finds keys and passwords in files. Works with the network blocked, hides the values, and never tests a key online.
#   ./scan_secrets.sh FOLDER
# First time: python3 -m venv ~/.bl && ~/.bl/bin/pip install betterleaks-cli==2.0.3
set -u
[ $# -eq 1 ] || { echo "usage: $0 FOLDER"; exit 2; }
bl=$(ls ~/.bl/lib/python3*/site-packages/betterleaks_cli/bin/betterleaks 2>/dev/null | head -1)
[ -n "$bl" ] || { echo "not installed, see the top of this file"; exit 2; }
out=$(mktemp --suffix=.json); trap 'rm -f "$out"' EXIT
unshare -rn "$bl" fs "$1" --redact -s --no-color -o "$out" 2>/dev/null; code=$?
[ $code -le 1 ] && [ -s "$out" ] || { echo "scan failed"; exit 2; }
python3 -I - "$out" <<'P'
import json, sys
d = json.load(open(sys.argv[1])); d = d if isinstance(d, list) else d.get("findings") or []
for x in d: print(x["confidence"], x["rule_id"], f'{x["location"]["path"]}:{x["location"]["start_line"]}')
print(len(d), "found"); sys.exit(1 if d else 0)
P
