#!/usr/bin/env bash
set -e

# Merged Resumes & Canon Reference PDF Builder for The Kingdoms of Ardovia
mkdir -p dist

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILDER="$SCRIPT_DIR/scripts/build-pdf.py"
CONFIG="$SCRIPT_DIR/configs/resumes-metadata.yaml"
DEFAULT_OUTPUT="dist/Ardovia_Resumes.pdf"

OUTPUT="${1:-$DEFAULT_OUTPUT}"

echo "[*] Building Ardovia Merged Resumes & Canon Reference to $OUTPUT..."
python3 "$BUILDER" --config "$CONFIG" --output "$OUTPUT"
