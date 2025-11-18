from __future__ import annotations

import argparse
from pathlib import Path

try:
    # Support running as a module `python -m src.run_pipeline`
    from .evaluation import build_report, load_gold_and_predictions  # type: ignore[import]
except ImportError:  # pragma: no cover - fallback for script execution
    from evaluation import build_report, load_gold_and_predictions  # type: ignore[import]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run entity/relation extraction evaluation against annotated enterprise text.",
    )
    parser.add_argument(
        "--gold",
        type=str,
        default="data/enterprise_texts.json",
        help="Path to the gold-standard annotations.",
    )
    parser.add_argument(
        "--predictions",
        type=str,
        default="data/enterprise_predictions.json",
        help="Path to the predicted annotations.",
    )
    parser.add_argument(
        "--report",
        type=str,
        default="reports/eval_results.json",
        help="Destination path for the generated report.",
    )
    parser.add_argument(
        "--template",
        type=str,
        default="test_report_template.json",
        help="Path to the test report template.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    gold_data, prediction_data = load_gold_and_predictions(args.gold, args.predictions)
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    build_report(gold_data, prediction_data, args.template, args.report)
    print(f"Evaluation report written to {args.report}")


if __name__ == "__main__":
    main()
