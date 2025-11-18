"""
Evaluation Module
Provides metrics and evaluation tools for entity and relation extraction.
"""

import json
from typing import List, Dict, Set, Tuple
from dataclasses import dataclass, asdict
from entity_extractor import Entity
from relation_extractor import Relation


@dataclass
class EvaluationMetrics:
    """Stores evaluation metrics."""
    precision: float
    recall: float
    f1_score: float
    true_positives: int
    false_positives: int
    false_negatives: int
    
    def to_dict(self) -> Dict:
        """Convert metrics to dictionary."""
        return asdict(self)


class Evaluator:
    """Evaluate entity and relation extraction performance."""
    
    def __init__(self, exact_match: bool = False):
        """
        Initialize evaluator.
        
        Args:
            exact_match: If True, require exact text match; else allow overlap
        """
        self.exact_match = exact_match
    
    def evaluate_entities(
        self, 
        predicted: List[Entity], 
        ground_truth: List[Entity]
    ) -> EvaluationMetrics:
        """
        Evaluate entity extraction.
        
        Args:
            predicted: List of predicted entities
            ground_truth: List of ground truth entities
            
        Returns:
            EvaluationMetrics object
        """
        if self.exact_match:
            tp, fp, fn = self._exact_match_eval(predicted, ground_truth)
        else:
            tp, fp, fn = self._overlap_eval(predicted, ground_truth)
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        
        return EvaluationMetrics(
            precision=precision,
            recall=recall,
            f1_score=f1_score,
            true_positives=tp,
            false_positives=fp,
            false_negatives=fn
        )
    
    def _exact_match_eval(
        self, 
        predicted: List[Entity], 
        ground_truth: List[Entity]
    ) -> Tuple[int, int, int]:
        """Exact match evaluation."""
        pred_set = {(e.text, e.type, e.start, e.end) for e in predicted}
        gt_set = {(e.text, e.type, e.start, e.end) for e in ground_truth}
        
        tp = len(pred_set & gt_set)
        fp = len(pred_set - gt_set)
        fn = len(gt_set - pred_set)
        
        return tp, fp, fn
    
    def _overlap_eval(
        self, 
        predicted: List[Entity], 
        ground_truth: List[Entity]
    ) -> Tuple[int, int, int]:
        """Overlap-based evaluation."""
        matched_pred = set()
        matched_gt = set()
        
        for i, pred in enumerate(predicted):
            for j, gt in enumerate(ground_truth):
                if self._entities_overlap(pred, gt) and pred.type == gt.type:
                    matched_pred.add(i)
                    matched_gt.add(j)
        
        tp = len(matched_pred)
        fp = len(predicted) - len(matched_pred)
        fn = len(ground_truth) - len(matched_gt)
        
        return tp, fp, fn
    
    def _entities_overlap(self, e1: Entity, e2: Entity) -> bool:
        """Check if two entities overlap."""
        return not (e1.end <= e2.start or e2.end <= e1.start)
    
    def evaluate_relations(
        self, 
        predicted: List[Relation], 
        ground_truth: List[Relation]
    ) -> EvaluationMetrics:
        """
        Evaluate relation extraction.
        
        Args:
            predicted: List of predicted relations
            ground_truth: List of ground truth relations
            
        Returns:
            EvaluationMetrics object
        """
        pred_set = {
            (r.subject.text, r.predicate, r.object.text) 
            for r in predicted
        }
        gt_set = {
            (r.subject.text, r.predicate, r.object.text) 
            for r in ground_truth
        }
        
        tp = len(pred_set & gt_set)
        fp = len(pred_set - gt_set)
        fn = len(gt_set - pred_set)
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        
        return EvaluationMetrics(
            precision=precision,
            recall=recall,
            f1_score=f1_score,
            true_positives=tp,
            false_positives=fp,
            false_negatives=fn
        )
    
    def evaluate_by_type(
        self, 
        predicted: List[Entity], 
        ground_truth: List[Entity]
    ) -> Dict[str, EvaluationMetrics]:
        """
        Evaluate entities grouped by type.
        
        Args:
            predicted: List of predicted entities
            ground_truth: List of ground truth entities
            
        Returns:
            Dictionary mapping entity types to metrics
        """
        # Get all entity types
        all_types = set(e.type for e in predicted + ground_truth)
        
        results = {}
        for entity_type in all_types:
            pred_typed = [e for e in predicted if e.type == entity_type]
            gt_typed = [e for e in ground_truth if e.type == entity_type]
            
            results[entity_type] = self.evaluate_entities(pred_typed, gt_typed)
        
        return results
    
    def generate_report(
        self,
        entity_metrics: EvaluationMetrics,
        relation_metrics: EvaluationMetrics,
        entity_type_metrics: Dict[str, EvaluationMetrics] = None
    ) -> Dict:
        """
        Generate comprehensive evaluation report.
        
        Args:
            entity_metrics: Overall entity metrics
            relation_metrics: Overall relation metrics
            entity_type_metrics: Per-type entity metrics
            
        Returns:
            Dictionary containing the full report
        """
        report = {
            'overall': {
                'entities': entity_metrics.to_dict(),
                'relations': relation_metrics.to_dict()
            }
        }
        
        if entity_type_metrics:
            report['by_entity_type'] = {
                entity_type: metrics.to_dict()
                for entity_type, metrics in entity_type_metrics.items()
            }
        
        # Calculate aggregate scores
        report['summary'] = {
            'avg_entity_f1': entity_metrics.f1_score,
            'avg_relation_f1': relation_metrics.f1_score,
            'overall_f1': (entity_metrics.f1_score + relation_metrics.f1_score) / 2
        }
        
        return report
    
    def save_report(self, report: Dict, filepath: str):
        """Save evaluation report to JSON file."""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
    
    def compare_results(
        self, 
        results1: Dict, 
        results2: Dict, 
        name1: str = "Model 1", 
        name2: str = "Model 2"
    ) -> Dict:
        """
        Compare two evaluation results.
        
        Args:
            results1: First evaluation report
            results2: Second evaluation report
            name1: Name of first model
            name2: Name of second model
            
        Returns:
            Comparison report
        """
        comparison = {
            'models': [name1, name2],
            'entity_comparison': {
                name1: results1['overall']['entities'],
                name2: results2['overall']['entities'],
                'difference': {
                    'f1_score': results1['overall']['entities']['f1_score'] - 
                               results2['overall']['entities']['f1_score'],
                    'precision': results1['overall']['entities']['precision'] - 
                                results2['overall']['entities']['precision'],
                    'recall': results1['overall']['entities']['recall'] - 
                             results2['overall']['entities']['recall']
                }
            },
            'relation_comparison': {
                name1: results1['overall']['relations'],
                name2: results2['overall']['relations'],
                'difference': {
                    'f1_score': results1['overall']['relations']['f1_score'] - 
                               results2['overall']['relations']['f1_score'],
                    'precision': results1['overall']['relations']['precision'] - 
                                results2['overall']['relations']['precision'],
                    'recall': results1['overall']['relations']['recall'] - 
                             results2['overall']['relations']['recall']
                }
            }
        }
        
        return comparison
