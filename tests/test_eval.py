from pathlib import Path
import sys

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from src import evaluation  # type: ignore[import]


def test_compute_precision_recall_f1_balanced_datasets() -> None:
    metrics = evaluation.compute_precision_recall_f1(
        ["a", "b", "c"],
        ["b", "c", "d"],
    )
    assert metrics["tp"] == 2
    assert metrics["precision"] == pytest.approx(2 / 3, rel=1e-3)
    assert metrics["recall"] == pytest.approx(2 / 3, rel=1e-3)
    assert metrics["f1"] == pytest.approx(2 / 3, rel=1e-3)


def test_score_entities_and_relations_consistency() -> None:
    gold = {
        "id": "doc-test",
        "entities": [
            {"text": "Acme Corp", "label": "ORG"},
            {"text": "Dana Wells", "label": "PERSON"},
        ],
        "relations": [
            {
                "label": "LEADS",
                "head": {"text": "Dana Wells", "label": "PERSON"},
                "tail": {"text": "Acme Corp", "label": "ORG"},
            }
        ],
    }
    prediction = {
        "id": "doc-test",
        "entities": [
            {"text": "Acme Corp", "label": "ORG"},
            {"text": "Dana Wells", "label": "PERSON"},
        ],
        "relations": [
            {
                "label": "LEADS",
                "head": {"text": "Dana Wells", "label": "PERSON"},
                "tail": {"text": "Acme Corp", "label": "ORG"},
            }
        ],
    }
    entity_metrics = evaluation.score_entities(prediction, gold)
    relation_metrics = evaluation.score_relations(prediction, gold)
    assert entity_metrics["precision"] == 1.0
    assert relation_metrics["recall"] == 1.0
    assert relation_metrics["f1"] == 1.0


def test_build_report_creates_json(tmp_path: Path) -> None:
    report_path = tmp_path / "reports" / "pipeline.json"
    evaluation.build_report(
        [
            {
                "id": "doc-1",
                "entities": [{"text": "Alpha", "label": "ORG"}],
                "relations": [],
            }
        ],
        [
            {
                "id": "doc-1",
                "entities": [{"text": "Alpha", "label": "ORG"}],
                "relations": [],
            }
        ],
        template_path="test_report_template.json",
        report_path=str(report_path),
    )
    assert report_path.exists()
    assert "aggregated_metrics" in evaluation.load_annotations(str(report_path))
