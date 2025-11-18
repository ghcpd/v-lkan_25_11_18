# Entity and Relation Extraction Evaluation Project

A complete, production-ready evaluation framework for entity extraction and relation extraction from semi-structured enterprise text.

## Project Structure

```
entity-relation-extraction/
├── src/
│   ├── __init__.py
│   └── extractor.py          # Core extraction modules
├── tests/
│   ├── __init__.py
│   └── test_extractor.py     # Unit tests
├── scripts/
│   ├── __init__.py
│   └── generate_report.py    # Test report generator
├── data/
│   ├── input/                # Input text files
│   └── output/               # Extraction results
├── reports/                  # Test reports and coverage
├── logs/                     # Application logs
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
├── setup.sh                 # Setup script
├── run_test.sh              # E2E test runner
├── test_report_template.json # Report template
└── README.md                # This file
```

## Installation

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Docker (optional, for containerized execution)

### Local Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd entity-relation-extraction
   ```

2. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

   Or manually:
   ```bash
   pip install -r requirements.txt
   python -m pytest tests/ -v
   ```

### Docker Installation

1. **Build the Docker image:**
   ```bash
   docker build -t entity-extraction .
   ```

2. **Run tests in container:**
   ```bash
   docker run --rm entity-extraction
   ```

## Usage

### Running Tests

**Full E2E Pipeline:**
```bash
chmod +x run_test.sh
./run_test.sh
```

**Run tests directly:**
```bash
python -m pytest tests/ -v
```

**Run with coverage:**
```bash
python -m pytest tests/ --cov=src --cov-report=html
```

### Using the Extraction API

```python
from src.extractor import ExtractionPipeline

# Initialize pipeline
pipeline = ExtractionPipeline()

# Process text
text = """
John Smith works for Acme Corporation located in New York, NY.
Contact him at john.smith@acme.com or call (555) 123-4567.
The meeting is scheduled for 12/25/2024 with a budget of $50,000.
"""

# Extract entities and relations
result = pipeline.process(text)

# Access results
print(f"Found {len(result['entities'])} entities")
print(f"Found {len(result['relations'])} relations")

for entity in result['entities']:
    print(f"{entity['label']}: {entity['text']}")

for relation in result['relations']:
    print(f"{relation['head']} --{relation['relation']}--> {relation['tail']}")
```

### Command-Line Usage

```python
# Example script
from src.extractor import ExtractionPipeline
import json

pipeline = ExtractionPipeline()
text = "Your text here..."
result = pipeline.process(text)
print(json.dumps(result, indent=2))
```

## API Reference

### ExtractionPipeline

Main pipeline class for processing text.

#### Methods

- `process(text: str) -> Dict`: Process text and return entities and relations
  - **Parameters:**
    - `text` (str): Input text to process
  - **Returns:**
    - Dictionary with keys: `text`, `entities`, `relations`, `timestamp`

### EntityExtractor

Extracts entities from text.

#### Methods

- `extract(text: str) -> List[Entity]`: Extract entities from text
  - **Returns:** List of Entity objects

#### Supported Entity Types

- `PERSON`: Names of people
- `ORGANIZATION`: Company and organization names
- `EMAIL`: Email addresses
- `PHONE`: Phone numbers
- `DATE`: Dates in various formats
- `MONEY`: Monetary amounts
- `LOCATION`: Geographic locations
- `PRODUCT`: Product names

### RelationExtractor

Extracts relations between entities.

#### Methods

- `extract(text: str, entities: List[Entity]) -> List[Relation]`: Extract relations
  - **Returns:** List of Relation objects

#### Supported Relation Types

- `WORKS_FOR`: Person works for organization
- `LOCATED_IN`: Entity located in location
- `CONTACT`: Contact information relation
- `MANAGES`: Management relation
- `OWNS`: Ownership relation
- `COLLABORATES_WITH`: Collaboration relation

### Data Structures

#### Entity

```python
{
    "text": str,           # Extracted text
    "label": str,          # Entity type
    "start": int,          # Start position in text
    "end": int,            # End position in text
    "confidence": float    # Confidence score (0.0-1.0)
}
```

#### Relation

```python
{
    "head": str,           # Source entity text
    "relation": str,       # Relation type
    "tail": str,           # Target entity text
    "confidence": float    # Confidence score (0.0-1.0)
}
```

## Testing

### Running Unit Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_extractor.py -v

# Run specific test
pytest tests/test_extractor.py::TestEntityExtractor::test_extract_person -v
```

### Test Coverage

```bash
# Generate coverage report
pytest tests/ --cov=src --cov-report=html
# Open reports/coverage/index.html in browser
```

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure PYTHONPATH includes project root: `export PYTHONPATH="${PYTHONPATH}:$(pwd)"`
   - Verify all dependencies are installed: `pip install -r requirements.txt`

2. **Test Failures**
   - Check Python version: `python --version` (requires 3.11+)
   - Verify test data format matches expected structure
   - Review test output for specific error messages

3. **Docker Build Issues**
   - Ensure Dockerfile is in project root
   - Check Docker daemon is running: `docker ps`
   - Review build logs for specific errors

4. **Permission Denied (Linux/Mac)**
   - Make scripts executable: `chmod +x setup.sh run_test.sh`

5. **No Entities/Relations Extracted**
   - Verify input text format matches expected patterns
   - Check that text contains recognizable entity patterns
   - Review entity patterns in `src/extractor.py`

### Debug Mode

Enable verbose output:
```bash
pytest tests/ -v -s
```

## Performance Considerations

- Entity extraction uses regex patterns - may be slower on very long texts
- Relation extraction complexity: O(n²) where n is number of entities
- For production use, consider:
  - Caching frequently processed texts
  - Using more efficient NLP libraries (spaCy, NLTK)
  - Implementing batch processing for multiple texts

## Extending the Framework

### Adding New Entity Types

1. Add pattern to `EntityExtractor.patterns`:
```python
self.patterns['NEW_TYPE'] = [r'pattern1', r'pattern2']
```

2. Add test cases in `tests/test_extractor.py`

### Adding New Relation Types

1. Add pattern to `RelationExtractor.relation_patterns`:
```python
self.relation_patterns['NEW_RELATION'] = [r'pattern1', r'pattern2']
```

2. Add test cases in `tests/test_extractor.py`

## License

This project is provided as-is for evaluation purposes.

## Contributing

1. Add tests for new features
2. Ensure all tests pass: `pytest tests/ -v`
3. Update documentation as needed
4. Follow existing code style

## Contact

For issues or questions, please refer to the project documentation or create an issue in the project repository.

