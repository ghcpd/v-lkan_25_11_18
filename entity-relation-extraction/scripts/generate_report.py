#!/usr/bin/env python3
"""
Generate test report from pytest results.
"""

import json
import sys
import os
from datetime import datetime
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    import pytest
    import subprocess
except ImportError:
    print("Error: pytest not installed")
    sys.exit(1)


def load_coverage_data():
    """Load coverage data from JSON report."""
    coverage_file = Path("reports/coverage.json")
    if coverage_file.exists():
        with open(coverage_file, 'r') as f:
            return json.load(f)
    return None


def generate_report():
    """Generate test report."""
    template_file = Path("test_report_template.json")
    
    if not template_file.exists():
        print(f"Error: Template file not found: {template_file}")
        return None
    
    with open(template_file, 'r') as f:
        report = json.load(f)
    
    # Update timestamp
    report['timestamp'] = datetime.now().isoformat()
    
    # Load coverage data if available
    coverage_data = load_coverage_data()
    if coverage_data:
        totals = coverage_data.get('totals', {})
        report['coverage'] = {
            'total_lines': totals.get('num_statements', 0),
            'covered_lines': totals.get('covered_lines', 0),
            'coverage_percentage': totals.get('percent_covered', 0.0)
        }
    
    # Save report
    report_file = Path("reports/test_report.json")
    report_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"Test report generated: {report_file}")
    return report


if __name__ == '__main__':
    report = generate_report()
    if report:
        print("\nReport Summary:")
        print(f"  Timestamp: {report['timestamp']}")
        if 'coverage' in report:
            print(f"  Coverage: {report['coverage'].get('coverage_percentage', 0):.2f}%")
        sys.exit(0)
    else:
        sys.exit(1)

