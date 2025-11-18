#!/bin/bash

# End-to-End Test Script for NLP Evaluation Project
# This script runs the complete pipeline including pytest execution

set -e  # Exit on error

echo "========================================"
echo "NLP Evaluation E2E Test Pipeline"
echo "========================================"
echo ""

# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    echo "[1/5] Activating virtual environment (Linux/Mac)..."
    source venv/bin/activate
elif [ -f "venv/Scripts/activate" ]; then
    echo "[1/5] Activating virtual environment (Windows)..."
    source venv/Scripts/activate
else
    echo "[1/5] No virtual environment found, using system Python..."
fi
echo ""

# Create necessary directories
echo "[2/5] Creating/verifying directories..."
mkdir -p data
mkdir -p reports
mkdir -p htmlcov
echo "✓ Directories ready"
echo ""

# Run pytest with coverage
echo "[3/5] Running pytest test suite..."
echo "----------------------------------------"
pytest tests/ -v \
    --cov=src \
    --cov-report=html \
    --cov-report=term \
    --cov-report=xml \
    --tb=short

test_result=$?
echo "----------------------------------------"

if [ $test_result -eq 0 ]; then
    echo "✓ All tests passed"
else
    echo "✗ Some tests failed (exit code: $test_result)"
fi
echo ""

# Run the main pipeline demo
echo "[4/5] Running pipeline demo..."
echo "----------------------------------------"
python src/pipeline.py

pipeline_result=$?
echo "----------------------------------------"

if [ $pipeline_result -eq 0 ]; then
    echo "✓ Pipeline executed successfully"
else
    echo "✗ Pipeline execution failed (exit code: $pipeline_result)"
fi
echo ""

# Generate test report
echo "[5/5] Generating test report..."

# Create a summary report
cat > reports/test_summary.txt << EOF
NLP Evaluation Test Summary
===========================
Date: $(date)
Test Exit Code: $test_result
Pipeline Exit Code: $pipeline_result

Test Coverage Report:
--------------------
See htmlcov/index.html for detailed coverage report

Individual Test Results:
-----------------------
See pytest output above for detailed test results

Pipeline Execution:
------------------
See pipeline output above for extraction results
EOF

echo "✓ Test summary saved to reports/test_summary.txt"
echo ""

# Final summary
echo "========================================"
echo "E2E Pipeline Execution Complete"
echo "========================================"
echo ""
echo "Results Summary:"
echo "  - Tests: $([ $test_result -eq 0 ] && echo '✓ PASSED' || echo '✗ FAILED')"
echo "  - Pipeline: $([ $pipeline_result -eq 0 ] && echo '✓ PASSED' || echo '✗ FAILED')"
echo ""
echo "Generated Artifacts:"
echo "  - Coverage Report: htmlcov/index.html"
echo "  - XML Coverage: coverage.xml"
echo "  - Test Summary: reports/test_summary.txt"
echo ""

# Exit with failure if any component failed
if [ $test_result -ne 0 ] || [ $pipeline_result -ne 0 ]; then
    echo "Status: FAILED"
    exit 1
else
    echo "Status: SUCCESS"
    exit 0
fi
