# Project Structure

```
entity-relation-extraction/
│
├── src/                          # Source code
│   ├── __init__.py              # Package initialization
│   └── extractor.py             # Core extraction modules
│       ├── EntityExtractor      # Entity extraction class
│       ├── RelationExtractor    # Relation extraction class
│       └── ExtractionPipeline  # Complete pipeline
│
├── tests/                        # Test suite
│   ├── __init__.py              # Test package initialization
│   └── test_extractor.py       # Unit tests
│       ├── TestEntityExtractor # Entity extraction tests
│       ├── TestRelationExtractor # Relation extraction tests
│       └── TestExtractionPipeline # Pipeline tests
│
├── scripts/                      # Utility scripts
│   ├── __init__.py              # Scripts package initialization
│   └── generate_report.py       # Test report generator
│
├── data/                         # Data directories
│   ├── input/                   # Input text files
│   └── output/                  # Extraction results
│
├── reports/                      # Generated reports
│   ├── coverage/                # Coverage reports (HTML)
│   ├── coverage.json            # Coverage data (JSON)
│   └── test_report.json         # Test execution report
│
├── logs/                         # Application logs
│
├── requirements.txt              # Python dependencies
├── Dockerfile                   # Docker configuration
├── setup.sh                     # Setup script (install deps, run tests)
├── run_test.sh                  # E2E test runner
├── test_report_template.json    # Report template
├── README.md                    # Main documentation
└── PROJECT_STRUCTURE.md         # This file
```

## Directory Descriptions

### src/
Contains the core extraction logic:
- **extractor.py**: Main extraction classes and data structures

### tests/
Contains all unit tests:
- **test_extractor.py**: Comprehensive test suite covering all extraction functionality

### scripts/
Utility scripts for project management:
- **generate_report.py**: Generates test reports from pytest results

### data/
Data directories for input/output:
- **input/**: Place input text files here for processing
- **output/**: Extraction results are saved here

### reports/
Generated reports and coverage:
- Created automatically during test execution
- Contains HTML coverage reports and JSON test reports

### logs/
Application logs (if logging is enabled)

## File Descriptions

### requirements.txt
Minimal dependencies:
- pytest: Testing framework
- pytest-cov: Coverage reporting

### Dockerfile
Docker configuration for containerized execution:
- Based on Python 3.11-slim
- Installs dependencies
- Runs tests by default

### setup.sh
Setup script that:
1. Creates necessary directories
2. Installs dependencies
3. Runs tests
4. Verifies setup success

### run_test.sh
E2E test runner that:
1. Sets up environment
2. Runs pytest with coverage
3. Generates test reports
4. Provides exit codes for CI/CD

### test_report_template.json
Template for test reports with:
- Test summary statistics
- Coverage metrics
- Entity/relation extraction metrics
- Performance metrics

