#!/usr/bin/env bash
set -e

# World Bible PDF build runner for The Kingdoms of Ardovia
mkdir -p dist

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILDER="$SCRIPT_DIR/scripts/build-pdf.py"
DEFAULT_OUTPUT="dist/Ardovia_World_Bible.pdf"

if [ $# -eq 0 ]; then
  echo "[*] Building Ardovia World Bible to $DEFAULT_OUTPUT..."
  python3 "$BUILDER" --output "$DEFAULT_OUTPUT"
else
  python3 "$BUILDER" "$@"
fi