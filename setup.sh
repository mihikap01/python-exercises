#!/usr/bin/env bash
set -euo pipefail

PROJECT_NAME="python-exercises"
PYTHON=${PYTHON:-python3}
VENV_DIR=".venv"

echo "Setting up $PROJECT_NAME..."

# Check Python version
$PYTHON -c "import sys; assert sys.version_info >= (3, 10), 'Python 3.10+ required'" || exit 1

# Create venv
$PYTHON -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt

# Create data/model directories
mkdir -p data models

echo ""
echo "Setup complete!"
echo "Activate with: source $VENV_DIR/bin/activate"
