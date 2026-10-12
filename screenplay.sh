#!/usr/bin/env bash
set -e

# Screenplay PDF build runner for The Kingdoms of Ardovia
# Uses the fountain2pdf engine (WeasyPrint + screenplain) — NOT Afterwriting
mkdir -p dist

DEFAULT_SOURCE="screenplay/The_Kingdoms_Of_Ardovia_v1.fountain.md"
DEFAULT_OUTPUT="dist/The_Kingdoms_of_Ardovia_Screenplay.pdf"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLI="$SCRIPT_DIR/scripts/screenplay"

if [ $# -eq 0 ]; then
  echo "[*] Building default project screenplay to dist/:"
  echo "    Source: $DEFAULT_SOURCE"
  echo "    Output: $DEFAULT_OUTPUT"
  python3 "$CLI" build "$DEFAULT_SOURCE" --output "$DEFAULT_OUTPUT"
else
  if [[ "$1" == "build" || "$1" == "watch" || "$1" == "--help" || "$1" == "-h" ]]; then
    python3 "$CLI" "$@"
  else
    python3 "$CLI" build "$@"
  fi
fi
