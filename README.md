# v-lkan_25_11_18

This repository contains two complete projects:

## Projects

### 1. Quote Generator Web Application
A beautiful, interactive web application for generating random quotes with theme filtering and favorite quotes management.

**Location:** `quote-generator/`

**Features:**
- Random quote generation
- Theme filtering (Inspirational, Humor, Love)
- Favorite quotes saved to LocalStorage
- Clean, modern UI with animations
- Fully responsive design

**Quick Start:**
```bash
cd quote-generator
# Open index.html in your web browser
```

See [quote-generator/README.md](quote-generator/README.md) for details.

### 2. Entity and Relation Extraction Evaluation Project
A complete, production-ready evaluation framework for entity extraction and relation extraction from semi-structured enterprise text.

**Location:** `entity-relation-extraction/`

**Features:**
- Entity extraction (PERSON, ORGANIZATION, EMAIL, PHONE, DATE, MONEY, LOCATION, PRODUCT)
- Relation extraction (WORKS_FOR, LOCATED_IN, CONTACT, MANAGES, OWNS, COLLABORATES_WITH)
- Comprehensive unit tests (pytest)
- Docker support
- Test reporting and coverage
- Complete documentation

**Quick Start:**
```bash
cd entity-relation-extraction
chmod +x setup.sh run_test.sh
./setup.sh
./run_test.sh
```

See [entity-relation-extraction/README.md](entity-relation-extraction/README.md) for details.

## Project Structure

```
v-lkan_25_11_18/
├── quote-generator/              # Web application
│   ├── index.html
│   ├── styles.css
│   ├── quotes.js
│   ├── app.js
│   └── README.md
│
└── entity-relation-extraction/   # Evaluation framework
    ├── src/
    │   ├── __init__.py
    │   └── extractor.py
    ├── tests/
    │   ├── __init__.py
    │   └── test_extractor.py
    ├── scripts/
    │   ├── __init__.py
    │   └── generate_report.py
    ├── data/
    │   ├── input/
    │   └── output/
    ├── reports/
    ├── logs/
    ├── requirements.txt
    ├── Dockerfile
    ├── setup.sh
    ├── run_test.sh
    ├── test_report_template.json
    └── README.md
```

## Requirements

### Quote Generator
- Modern web browser (no installation required)

### Entity/Relation Extraction
- Python 3.11+
- pip
- Docker (optional)

## License

Both projects are provided as-is for evaluation and educational purposes.
