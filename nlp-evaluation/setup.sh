#!/bin/bash

# Setup script for NLP Evaluation Project
# This script installs dependencies, runs tests, and prepares directories

set -e  # Exit on error

echo "=================================="
echo "NLP Evaluation Project Setup"
echo "=================================="
echo ""

# Check Python version
echo "[1/6] Checking Python version..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Check if Python 3.8+ is installed
if ! python -c 'import sys; exit(0 if sys.version_info >= (3, 8) else 1)' 2>/dev/null; then
    echo "Error: Python 3.8 or higher is required"
    exit 1
fi
echo "✓ Python version check passed"
echo ""

# Create virtual environment
echo "[2/6] Creating virtual environment..."
if [ ! -d "venv" ]; then
    python -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "[3/6] Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
elif [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
else
    echo "Error: Could not find activation script"
    exit 1
fi
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "[4/6] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create necessary directories
echo "[5/6] Creating necessary directories..."
mkdir -p data
mkdir -p reports
mkdir -p tests
echo "✓ Directories created"
echo ""

# Run tests
echo "[6/6] Running tests..."
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
pytest tests/ -v --cov=src --cov-report=html --cov-report=term

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "✓ Setup completed successfully!"
    echo "=================================="
    echo ""
    echo "Next steps:"
    echo "  1. Activate the virtual environment:"
    echo "     - Linux/Mac: source venv/bin/activate"
    echo "     - Windows: venv\\Scripts\\activate"
    echo "  2. Run the pipeline: python src/pipeline.py"
    echo "  3. Run tests: pytest tests/ -v"
    echo "  4. View coverage: open htmlcov/index.html"
    echo ""
else
    echo ""
    echo "=================================="
    echo "✗ Setup completed with test failures"
    echo "=================================="
    echo "Please review the test output above"
    exit 1
fi
