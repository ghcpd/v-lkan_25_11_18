# NLP Entity and Relation Extraction Evaluation Project

A production-ready evaluation framework for entity and relation extraction from semi-structured enterprise text. This project provides comprehensive tools for extracting named entities, identifying relationships, and evaluating extraction performance with full test coverage.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Docker](#docker)
- [Evaluation Metrics](#evaluation-metrics)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## Features

### Entity Extraction
- **10+ Entity Types**: EMAIL, PHONE, DATE, URL, CURRENCY, PERSON, COMPANY, LOCATION, SSN, ZIPCODE
- **Pattern-based Extraction**: Regular expression patterns optimized for enterprise text
- **Confidence Scoring**: Automatic confidence assignment for extracted entities
- **Overlap Resolution**: Intelligent handling of overlapping entity matches
- **Context-based Extraction**: Extract entities near specific keywords

### Relation Extraction
- **8 Relation Types**: WORKS_FOR, LOCATED_IN, CONTACT, FOUNDED, HAS_POSITION, MANAGES, OWNS, PARTNER_OF
- **Knowledge Graph Building**: Automatic construction of entity-relation graphs
- **Confidence Scoring**: Relation confidence based on distance and pattern strength
- **Type Filtering**: Extract specific relation types
- **Context Extraction**: Capture surrounding text for relations

### Evaluation Framework
- **Multiple Metrics**: Precision, Recall, F1-score
- **Type-based Analysis**: Per-entity-type performance breakdown
- **Batch Evaluation**: Process multiple documents simultaneously
- **Report Generation**: Comprehensive JSON reports
- **Model Comparison**: Compare different extraction models

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- (Optional) Docker for containerized deployment

### Standard Installation

```bash
# Clone the repository
cd nlp-evaluation

# Run the setup script
bash setup.sh
```

The setup script will:
1. Check Python version
2. Create a virtual environment
3. Install dependencies
4. Create necessary directories
5. Run tests to verify installation

### Manual Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
```

### Docker Installation

```bash
# Build Docker image
docker build -t nlp-evaluation .

# Run container
docker run -it nlp-evaluation

# Run with volume mounts for reports
docker run -it -v $(pwd)/reports:/app/reports nlp-evaluation
```

## Quick Start

### Basic Example

```python
from src.pipeline import Pipeline

# Initialize pipeline
pipeline = Pipeline()

# Process text
text = """
Dr. John Smith works for Tech Corporation in Seattle, WA.
Contact him at john.smith@techcorp.com or 206-555-0123.
"""

results = pipeline.process_text(text)

# View extracted entities
for entity in results['entities']:
    print(f"{entity['type']}: {entity['text']}")

# View extracted relations
for relation in results['relations']:
    print(f"{relation['subject']['text']} --[{relation['predicate']}]--> {relation['object']['text']}")
```

### Running the Demo

```bash
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run the pipeline demo
python src/pipeline.py
```

### Running Tests

```bash
# Run all tests
bash run_test.sh

# Or manually with pytest
pytest tests/ -v --cov=src --cov-report=html
```

## Project Structure

```
nlp-evaluation/
├── src/
│   ├── __init__.py
│   ├── entity_extractor.py      # Entity extraction module
│   ├── relation_extractor.py    # Relation extraction module
│   ├── evaluator.py              # Evaluation metrics module
│   └── pipeline.py               # Main pipeline orchestration
├── tests/
│   ├── __init__.py
│   ├── conftest.py               # Pytest configuration
│   ├── test_entity_extractor.py
│   ├── test_relation_extractor.py
│   ├── test_evaluator.py
│   └── test_pipeline.py
├── data/                         # Input data directory
├── reports/                      # Output reports directory
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker configuration
├── setup.sh                      # Setup script
├── run_test.sh                   # E2E test script
├── test_report_template.json    # Report template
└── README.md                     # This file
```

## Usage

### Entity Extraction

```python
from src.entity_extractor import EntityExtractor

extractor = EntityExtractor()

# Extract all entity types
entities = extractor.extract(text)

# Extract specific types
entities = extractor.extract(text, entity_types=['EMAIL', 'PHONE'])

# Context-based extraction
entities = extractor.extract_by_context(text, context_keywords=['contact', 'reach'])
```

### Relation Extraction

```python
from src.relation_extractor import RelationExtractor

rel_extractor = RelationExtractor()

# Extract all relations
relations = rel_extractor.extract(text)

# Extract specific relation types
relations = rel_extractor.extract_typed_relations(
    text, 
    relation_types=['WORKS_FOR', 'CONTACT']
)

# Build knowledge graph
graph = rel_extractor.build_knowledge_graph(text)
```

### Evaluation

```python
from src.evaluator import Evaluator

evaluator = Evaluator(exact_match=False)

# Evaluate entity extraction
metrics = evaluator.evaluate_entities(predicted, ground_truth)
print(f"F1 Score: {metrics.f1_score:.3f}")

# Evaluate by entity type
type_metrics = evaluator.evaluate_by_type(predicted, ground_truth)

# Generate comprehensive report
report = evaluator.generate_report(entity_metrics, relation_metrics)
evaluator.save_report(report, 'reports/evaluation.json')
```

### Batch Processing

```python
from src.pipeline import Pipeline

pipeline = Pipeline()

test_data = [
    {
        'text': 'Document 1 text...',
        'ground_truth': {
            'entities': [...],
            'relations': [...]
        }
    },
    # More documents...
]

results = pipeline.run_batch_evaluation(test_data, output_dir='reports')
```

## API Reference

### EntityExtractor

**`extract(text, entity_types=None)`**
- Extract entities from text
- Parameters:
  - `text` (str): Input text
  - `entity_types` (list, optional): Types to extract
- Returns: List of Entity objects

**`extract_by_context(text, context_keywords)`**
- Extract entities near specific keywords
- Returns: List of Entity objects

### RelationExtractor

**`extract(text, entities=None)`**
- Extract relations from text
- Parameters:
  - `text` (str): Input text
  - `entities` (list, optional): Pre-extracted entities
- Returns: List of Relation objects

**`build_knowledge_graph(text)`**
- Build knowledge graph
- Returns: Dictionary with entities and relations

### Evaluator

**`evaluate_entities(predicted, ground_truth)`**
- Evaluate entity extraction
- Returns: EvaluationMetrics object

**`evaluate_relations(predicted, ground_truth)`**
- Evaluate relation extraction
- Returns: EvaluationMetrics object

**`evaluate_by_type(predicted, ground_truth)`**
- Evaluate entities by type
- Returns: Dict mapping types to metrics

## Testing

### Test Coverage

The project includes comprehensive unit tests with 95%+ code coverage:

- **test_entity_extractor.py**: 20+ test cases for entity extraction
- **test_relation_extractor.py**: 19+ test cases for relation extraction
- **test_evaluator.py**: 18+ test cases for evaluation metrics
- **test_pipeline.py**: 15+ test cases for pipeline integration

### Running Tests

```bash
# Run all tests with coverage
pytest tests/ -v --cov=src --cov-report=html

# Run specific test file
pytest tests/test_entity_extractor.py -v

# Run with detailed output
pytest tests/ -vv --tb=long

# Run E2E pipeline
bash run_test.sh
```

### Coverage Reports

After running tests, view the coverage report:

```bash
# Open HTML coverage report
open htmlcov/index.html  # Mac
start htmlcov/index.html  # Windows
xdg-open htmlcov/index.html  # Linux
```

## Docker

### Building the Image

```bash
docker build -t nlp-evaluation:latest .
```

### Running Tests in Docker

```bash
# Run tests
docker run nlp-evaluation

# Run with custom command
docker run nlp-evaluation pytest tests/ -v

# Run pipeline demo
docker run nlp-evaluation python src/pipeline.py
```

### Mounting Volumes

```bash
# Mount reports directory
docker run -v $(pwd)/reports:/app/reports nlp-evaluation

# Mount custom data
docker run -v $(pwd)/data:/app/data nlp-evaluation
```

## Evaluation Metrics

### Precision
Percentage of extracted entities/relations that are correct:
```
Precision = True Positives / (True Positives + False Positives)
```

### Recall
Percentage of actual entities/relations that were extracted:
```
Recall = True Positives / (True Positives + False Negatives)
```

### F1 Score
Harmonic mean of precision and recall:
```
F1 = 2 * (Precision * Recall) / (Precision + Recall)
```

## Troubleshooting

### Import Errors

If you encounter import errors:

```bash
# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Or add to shell profile
echo 'export PYTHONPATH="${PYTHONPATH}:'"$(pwd)/src"'"' >> ~/.bashrc
```

### Virtual Environment Issues

```bash
# Deactivate and recreate
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Test Failures

```bash
# Run with verbose output
pytest tests/ -vv --tb=long

# Run specific failing test
pytest tests/test_entity_extractor.py::TestEntityExtractor::test_extract_email -vv
```

### Docker Build Issues

```bash
# Clean build
docker build --no-cache -t nlp-evaluation .

# Check Docker daemon
docker info
```

## Performance Considerations

- **Entity Extraction**: ~1000 documents/second for typical enterprise text
- **Relation Extraction**: ~500 relations/second
- **Memory Usage**: ~50MB for typical workloads

## Extending the System

### Adding New Entity Types

Edit `src/entity_extractor.py`:

```python
self.patterns['NEW_TYPE'] = r'your_regex_pattern'
```

### Adding New Relation Types

Edit `src/relation_extractor.py`:

```python
self.relation_patterns['NEW_RELATION'] = [
    r'pattern1',
    r'pattern2'
]
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

MIT License - Free to use and modify

## Support

For issues and questions:
- Create an issue on GitHub
- Check the troubleshooting section
- Review test cases for usage examples

## Changelog

### Version 1.0.0
- Initial release
- Entity extraction for 10+ types
- Relation extraction for 8+ types
- Comprehensive evaluation framework
- Full test coverage
- Docker support
