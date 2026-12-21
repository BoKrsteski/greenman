```bash
#!/usr/bin/env bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MYDIR="$HOME/bin"

echo
echo " GREENMAN - Setup"
echo " ----------------"
echo

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python3 was not found. Trying to install it..."

    if command -v apt >/dev/null 2>&1; then
        sudo apt update && sudo apt install -y python3
    elif command -v dnf >/dev/null 2>&1; then
        sudo dnf install -y python3
    elif command -v pacman >/dev/null 2>&1; then
        sudo pacman -Sy --needed --noconfirm python
    elif command -v zypper >/dev/null 2>&1; then
        sudo zypper install -y python3
    elif command -v apk >/dev/null 2>&1; then
        sudo apk add python3
    elif command -v xbps-install >/dev/null 2>&1; then
        sudo xbps-install -Sy python3
    elif command -v emerge >/dev/null 2>&1; then
        sudo emerge dev-lang/python
    elif command -v brew >/dev/null 2>&1; then
        brew install python
    else
        echo "No supported package manager found."
        echo "Please install Python3 manually."
        exit 1
    fi

    if ! command -v python3 >/dev/null 2>&1; then
        echo "Python installation failed."
        exit 1
    fi
fi

echo "Python found: $(python3 --version)"

if [[ -f "$SCRIPT_DIR/CLIgreenman.py" ]]; then
    PY_FILE="$SCRIPT_DIR/CLIgreenman.py"
elif [[ -f "$SCRIPT_DIR/../CLIgreenman.py" ]]; then
    PY_FILE="$SCRIPT_DIR/../CLIgreenman.py"
else
    echo "ERROR: CLIgreenman.py could not be found."
    exit 1
fi
mkdir -p "$MYDIR"

cat > "$MYDIR/greenman" <<EOF
#!/usr/bin/env bash
python3 "$PY_FILE" "\$@"
EOF

chmod +x "$MYDIR/greenman"

if [[ ":$PATH:" != *":$MYDIR:"* ]]; then
    echo "Adding $MYDIR to PATH..."

    SHELL_NAME="$(basename "$SHELL")"

    if [[ "$SHELL_NAME" == "zsh" ]]; then
        PROFILE="$HOME/.zshrc"
    else
        PROFILE="$HOME/.bashrc"
    fi

    if ! grep -Fq 'export PATH="$HOME/bin:$PATH"' "$PROFILE" 2>/dev/null; then
        echo 'export PATH="$HOME/bin:$PATH"' >> "$PROFILE"
    fi

    export PATH="$MYDIR:$PATH"
fi

greenman v --init

read -p "Press Enter to exit..."
```