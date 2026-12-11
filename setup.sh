#!/usr/bin/env bash
# Create the .venv and install dependencies. Safe to re-run.
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -d .venv ]; then
    python3 -m venv .venv
fi

.venv/bin/pip install --quiet --upgrade pip
.venv/bin/pip install --quiet -r requirements.txt

if [ -z "${AOC_SESSION:-}" ] && [ ! -f "$HOME/.config/aocd/token" ]; then
    echo "Warning: no Advent of Code session token found."
    echo "Set AOC_SESSION or save your adventofcode.com session cookie to ~/.config/aocd/token"
fi

echo "Done. Activate with: source .venv/bin/activate"