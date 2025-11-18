#!/bin/bash

set -e

echo "=========================================="
echo "Setting up Entity/Relation Extraction Project"
echo "=========================================="

# Create necessary directories
echo "Creating directories..."
mkdir -p data/input
mkdir -p data/output
mkdir -p logs
mkdir -p reports

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Run tests
echo "Running tests..."
python -m pytest tests/ -v --tb=short

# Check if tests passed
if [ $? -eq 0 ]; then
    echo "=========================================="
    echo "Setup completed successfully!"
    echo "=========================================="
else
    echo "=========================================="
    echo "Setup failed: Tests did not pass"
    echo "=========================================="
    exit 1
fi

