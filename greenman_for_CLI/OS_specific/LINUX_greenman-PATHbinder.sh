#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if command -v python3 >/dev/null 2>&1; then

    if [[ -f "$SCRIPT_DIR/CLIgreenman.py" ]]; then
        PY_FILE="$SCRIPT_DIR/CLIgreenman.py"
    else
        PY_FILE="$SCRIPT_DIR/../CLIgreenman.py"
    fi
    mkdir -p ~/bin
    ln -sf "$PY_FILE" ~/bin/greenman
    chmod +x "$PY_FILE"
    "$HOME/bin/greenman"  v --init
else
    echo "In order to run greenman, you must have python3 installed!"
    printf '\033]8;;https://www.python.org/downloads/\033\\Get it here\033]8;;\033\\\n'   
read -p "Press Enter to exit..."   