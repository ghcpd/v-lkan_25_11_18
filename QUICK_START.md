# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Quote Application (1 minute)

```bash
# Navigate to the quote app
cd quote-app

# Open in your default browser
# Windows:
start index.html

# Mac:
open index.html

# Linux:
xdg-open index.html
```

That's it! The app is ready to use.

### NLP Evaluation Project (4 minutes)

#### Option 1: Automated Setup (Recommended)

```bash
# Navigate to the project
cd nlp-evaluation

# Run the setup script
bash setup.sh

# This will:
# - Create virtual environment
# - Install dependencies
# - Run tests to verify
```

#### Option 2: Quick Demo

```bash
cd nlp-evaluation

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Run the demo
python src/pipeline.py
```

#### Option 3: Docker (If you have Docker installed)

```bash
cd nlp-evaluation

# Build and run
docker build -t nlp-eval . && docker run nlp-eval
```

## 📝 Common Commands

### Quote Application

**Test Features:**
1. Open `index.html` in browser
2. Click "Generate Quote"
3. Select different themes from dropdown
4. Click "Add to Favorites"
5. Toggle favorites section
6. Test on mobile device (responsive)

### NLP Evaluation

**Run Tests:**
```bash
cd nlp-evaluation
pytest tests/ -v
```

**Run with Coverage:**
```bash
pytest tests/ -v --cov=src --cov-report=html
```

**Run E2E Pipeline:**
```bash
bash run_test.sh
```

**Run Demo:**
```bash
python src/pipeline.py
```

**View Coverage Report:**
```bash
# After running tests with coverage
open htmlcov/index.html  # Mac
start htmlcov/index.html  # Windows
xdg-open htmlcov/index.html  # Linux
```

## 🔍 Quick Examples

### Quote App - Using in Your Project

```html
<!-- Include the scripts in your HTML -->
<script src="quotes.js"></script>
<script src="app.js"></script>

<!-- Or use just the quote database -->
<script src="quotes.js"></script>
<script>
  // Get all quotes
  const allQuotes = getAllQuotes();
  
  // Get quotes from specific theme
  const funnyQuotes = quotesDatabase.humor;
</script>
```

### NLP Evaluation - Quick Code Example

```python
from src.pipeline import Pipeline

# Initialize
pipeline = Pipeline()

# Process text
text = "Contact Dr. Smith at smith@company.com"
results = pipeline.process_text(text)

# Print entities
for entity in results['entities']:
    print(f"{entity['type']}: {entity['text']}")

# Print relations
for relation in results['relations']:
    print(f"{relation['predicate']}: {relation['subject']['text']} -> {relation['object']['text']}")
```

## 🎯 What to Try First

### Quote Application
1. ✅ Generate a few random quotes
2. ✅ Try different themes
3. ✅ Add some favorites
4. ✅ Remove a favorite
5. ✅ Resize browser window (test responsive design)

### NLP Evaluation
1. ✅ Run `python src/pipeline.py` to see demo
2. ✅ Run `pytest tests/ -v` to see tests
3. ✅ Check `nlp-evaluation/README.md` for API details
4. ✅ Try modifying the sample text in `pipeline.py`

## 📚 Next Steps

### For Quote Application
- Read `quote-app/README.md`
- Customize the quote database in `quotes.js`
- Modify styling in `styles.css`
- Add new themes
- Integrate into your website

### For NLP Evaluation
- Read `nlp-evaluation/README.md`
- Run the full test suite
- Try batch processing
- Add new entity types
- Add new relation patterns
- Generate evaluation reports

## ⚠️ Troubleshooting Quick Fixes

### Quote App Not Working?
```bash
# Make sure you're opening the file, not viewing raw HTML
# Use a web server if needed (optional):
python -m http.server 8000
# Then visit: http://localhost:8000
```

### Python Import Errors?
```bash
# Make sure you're in the right directory
cd nlp-evaluation

# Set Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Or on Windows PowerShell:
$env:PYTHONPATH = "$env:PYTHONPATH;$(Get-Location)\src"
```

### Tests Not Running?
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

## 📊 Quick Reference

### Quote App Files
- `index.html` - Main page
- `styles.css` - All styling
- `quotes.js` - Quote database
- `app.js` - Application logic

### NLP Files
- `src/entity_extractor.py` - Extract entities
- `src/relation_extractor.py` - Extract relations
- `src/evaluator.py` - Calculate metrics
- `src/pipeline.py` - Main orchestrator

### Entity Types
EMAIL, PHONE, DATE, URL, CURRENCY, PERSON, COMPANY, LOCATION, SSN, ZIPCODE

### Relation Types
WORKS_FOR, LOCATED_IN, CONTACT, FOUNDED, HAS_POSITION, MANAGES, OWNS, PARTNER_OF

## 🎓 Learning Path

1. **Start with Quote App** (Easy)
   - Open and explore the UI
   - Read the JavaScript code
   - Understand LocalStorage usage

2. **Move to NLP Demo** (Medium)
   - Run the demo script
   - Examine the output
   - Read the pipeline code

3. **Explore Tests** (Advanced)
   - Run the test suite
   - Read test cases
   - Understand fixtures

4. **Customize & Extend** (Expert)
   - Add new entity types
   - Add new relation patterns
   - Create custom evaluations

## 💡 Pro Tips

### Quote Application
- Use browser DevTools to inspect LocalStorage
- Check Console for any JavaScript errors
- Use Network tab to see resource loading

### NLP Evaluation
- Use `-vv` flag with pytest for verbose output
- Check `htmlcov/index.html` for coverage gaps
- Use `--tb=short` for concise error messages
- Run specific tests: `pytest tests/test_entity_extractor.py::TestEntityExtractor::test_extract_email`

## ✅ Verification Checklist

### Quote App Working If:
- [ ] Page loads without errors
- [ ] Quote appears when clicking "Generate"
- [ ] Themes filter correctly
- [ ] Favorites save and persist
- [ ] UI is responsive

### NLP Evaluation Working If:
- [ ] `python src/pipeline.py` runs successfully
- [ ] Tests pass with `pytest tests/ -v`
- [ ] No import errors
- [ ] Reports generate in `reports/` directory
- [ ] Coverage report generates

## 🔗 Documentation Links

- Main README: `README.md`
- Quote App Guide: `quote-app/README.md`
- NLP Guide: `nlp-evaluation/README.md`
- Structure Details: `PROJECT_STRUCTURE.md`

---

**Need more help?** Check the full README files or examine the test cases for detailed examples!
