#!/bin/bash

set -euo pipefail

echo "[1/5] Installing uv..."

if [ ! -x /usr/local/bin/uv ]; then
    curl -LsSf https://astral.sh/uv/install.sh | \
        env UV_UNMANAGED_INSTALL=/usr/local/bin sh
fi

/usr/local/bin/uv --version

echo "[2/5] Creating installation directory..."

REPO_URL="https://github.com/winy-git/cloud-computing-axip.git"
INSTALL_DIR="/opt/cloud-computing-axip"
SHOP_DIR="$INSTALL_DIR/axip_mall/front_page"

mkdir -p /opt

echo "[3/5] Cloning GitHub repository..."

if [ ! -d "$INSTALL_DIR/.git" ]; then
    GIT_TERMINAL_PROMPT=0 git clone \
        --branch main \
        "$REPO_URL" \
        "$INSTALL_DIR"
fi

echo "[4/5] Installing Python dependencies..."

cd "$SHOP_DIR"

/usr/local/bin/uv sync --locked

echo "[5/5] Checking Python environment..."

/usr/local/bin/uv run --no-sync python \
    -c "import flask; import waitress; print('Python environment OK')"

echo "Shop installation completed."