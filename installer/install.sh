```bash
#!/bin/bash

# WannaShop Installer - Linux

set -e

# Configuration
REPO_URL="https://github.com/pythonbyfrogs/WannaShop.git"
INSTALL_DIR="$HOME/.local/share/wannashop"
BIN_DIR="$HOME/.local/bin"

echo "========================="
echo "   WannaShop Installer"
echo "========================="

# Check dependencies
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    exit 1
fi

if ! command -v git &> /dev/null; then
    echo "Error: Git is not installed."
    exit 1
fi

# Prepare directories
mkdir -p "$HOME/.local/share"
mkdir -p "$BIN_DIR"

# Download project
echo "Downloading WannaShop..."

if [ -d "$INSTALL_DIR" ]; then
    rm -rf "$INSTALL_DIR"
fi

git clone "$REPO_URL" "$INSTALL_DIR"

# Create virtual environment
echo "Creating virtual environment..."

python3 -m venv "$INSTALL_DIR/.venv"

# Install project and dependencies
echo "Installing dependencies..."

"$INSTALL_DIR/.venv/bin/pip" install "$INSTALL_DIR"

# Create terminal command
echo "Creating terminal command..."

cat > "$BIN_DIR/wannashop" << EOF
#!/bin/bash
"$INSTALL_DIR/.venv/bin/wannashop" "\$@"
EOF

chmod +x "$BIN_DIR/wannashop"

echo "========================="
echo " WannaShop installed!"
echo "========================="

echo "Run with: wannashop"
echo "If command is not found, check if ~/.local/bin is in PATH."
```