#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -f "$SCRIPT_DIR/CLIgreenman.py" ]]; then
    PY_FILE="$SCRIPT_DIR/CLIgreenman.py"
else
    PY_FILE="$SCRIPT_DIR/../CLIgreenman.py"
fi
ln -sf "$PY_FILE" ~/bin/greenman
chmod +x "$PY_FILE"
greenman v --init
read -p "Press Enter to exit..."   