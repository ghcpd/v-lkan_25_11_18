#!/usr/bin/env bash
set -euo pipefail

./setup.sh
python -m src.run_pipeline --gold data/enterprise_texts.json --predictions data/enterprise_predictions.json --report reports/eval_results.json
pytest
