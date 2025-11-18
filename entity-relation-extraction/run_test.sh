#!/bin/bash

set -e

echo "=========================================="
echo "Running Entity/Relation Extraction E2E Pipeline"
echo "=========================================="

# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Run pytest with coverage
echo "Running pytest with coverage..."
python -m pytest tests/ \
    -v \
    --tb=short \
    --cov=src \
    --cov-report=html:reports/coverage \
    --cov-report=json:reports/coverage.json \
    --cov-report=term \
    -p no:warnings

# Check test results
TEST_EXIT_CODE=$?

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "=========================================="
    echo "All tests passed successfully!"
    echo "=========================================="
    
    # Generate test report
    echo "Generating test report..."
    python scripts/generate_report.py
    
    echo "=========================================="
    echo "E2E Pipeline completed successfully!"
    echo "Test reports available in reports/ directory"
    echo "=========================================="
else
    echo "=========================================="
    echo "Tests failed with exit code: $TEST_EXIT_CODE"
    echo "=========================================="
    exit $TEST_EXIT_CODE
fi

