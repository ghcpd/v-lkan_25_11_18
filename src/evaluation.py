from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Sequence, Tuple


def load_annotations(path: str) -> List[Dict]:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def _entity_key(entity: Mapping[str, str]) -> Tuple[str, str]:
    return entity["text"].strip().lower(), entity["label"].strip().upper()


def _relation_key(relation: Mapping[str, Mapping[str, str]]) -> Tuple[str, str, str]:
    head = relation.get("head", {}).get("text", "").strip().lower()
    tail = relation.get("tail", {}).get("text", "").strip().lower()
    label = relation.get("label", "").strip().upper()
    return label, head, tail


def compute_precision_recall_f1(predicted: Iterable, gold: Iterable) -> Dict[str, float]:
    predicted_set = set(predicted)
    gold_set = set(gold)
    true_positives = predicted_set & gold_set
    precision = len(true_positives) / len(predicted_set) if predicted_set else 0.0
    recall = len(true_positives) / len(gold_set) if gold_set else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if precision + recall else 0.0
    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "tp": len(true_positives),
        "predicted": len(predicted_set),
        "gold": len(gold_set),
    }


def score_entities(prediction: Dict, gold: Dict) -> Dict[str, float]:
    predicted_entities = [_entity_key(e) for e in prediction.get("entities", [])]
    gold_entities = [_entity_key(e) for e in gold.get("entities", [])]
    return compute_precision_recall_f1(predicted_entities, gold_entities)


def score_relations(prediction: Dict, gold: Dict) -> Dict[str, float]:
    predicted_relations = [_relation_key(r) for r in prediction.get("relations", [])]
    gold_relations = [_relation_key(r) for r in gold.get("relations", [])]
    return compute_precision_recall_f1(predicted_relations, gold_relations)


def aggregate_metrics(metrics: Sequence[Dict[str, float]]) -> Dict[str, float]:
    keys = {key for metric in metrics for key in metric if key not in ("tp", "predicted", "gold")}
    aggregate: Dict[str, float] = {key: 0.0 for key in keys}
    count = len(metrics)
    if count == 0:
        return {key: 0.0 for key in keys}
    for metric in metrics:
        for key in keys:
            aggregate[key] += metric.get(key, 0.0)
    return {key: round(value / count, 4) for key, value in aggregate.items()}


def build_report(
    gold: List[Dict],
    predictions: List[Dict],
    template_path: str,
    report_path: str,
) -> None:
    template = {}
    if Path(template_path).exists():
        with open(template_path, "r", encoding="utf-8") as handle:
            template = json.load(handle)
    else:
        template["project"] = "Enterprise Extraction Evaluation"
        template["metrics"] = []
    per_doc_results = []
    entity_metrics = []
    relation_metrics = []
    predictions_by_id = {prediction.get("id"): prediction for prediction in predictions}
    for gold_doc in gold:
        doc_id = gold_doc.get("id")
        prediction = predictions_by_id.get(doc_id, {})
        entity_score = score_entities(prediction, gold_doc)
        relation_score = score_relations(prediction, gold_doc)
        entity_metrics.append(entity_score)
        relation_metrics.append(relation_score)
        per_doc_results.append({
            "id": doc_id,
            "entity_metrics": entity_score,
            "relation_metrics": relation_score,
        })
    aggregated = {
        "entity": aggregate_metrics(entity_metrics),
        "relation": aggregate_metrics(relation_metrics),
    }
    report = {
        "project": template.get("project", "Enterprise Extraction Evaluation"),
        "description": template.get(
            "description",
            "This report captures entity and relation extraction evaluation results for semi-structured enterprise text.",
        ),
        "aggregated_metrics": aggregated,
        "per_document": per_doc_results,
    }
    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)


def load_gold_and_predictions(gold_path: str, pred_path: str) -> Tuple[List[Dict], List[Dict]]:  # type: ignore[misc]
    return load_annotations(gold_path), load_annotations(pred_path)
