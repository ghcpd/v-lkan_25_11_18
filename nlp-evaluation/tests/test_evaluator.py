"""
Unit tests for Evaluator module.
"""

import pytest
from src.entity_extractor import Entity
from src.relation_extractor import Relation
from src.evaluator import Evaluator, EvaluationMetrics


class TestEvaluator:
    """Test cases for Evaluator class."""
    
    @pytest.fixture
    def evaluator(self):
        """Create an Evaluator instance."""
        return Evaluator(exact_match=False)
    
    @pytest.fixture
    def exact_evaluator(self):
        """Create an Evaluator with exact matching."""
        return Evaluator(exact_match=True)
    
    @pytest.fixture
    def sample_entities(self):
        """Create sample entities for testing."""
        return [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
            Entity(text="555-1234", type="PHONE", start=20, end=28),
            Entity(text="New York", type="LOCATION", start=30, end=38),
        ]
    
    @pytest.fixture
    def sample_relations(self):
        """Create sample relations for testing."""
        e1 = Entity(text="John Smith", type="PERSON", start=0, end=10)
        e2 = Entity(text="Tech Corp", type="COMPANY", start=20, end=29)
        
        return [
            Relation(subject=e1, predicate="WORKS_FOR", object=e2, confidence=0.9)
        ]
    
    def test_evaluate_entities_perfect_match(self, evaluator, sample_entities):
        """Test evaluation with perfect match."""
        metrics = evaluator.evaluate_entities(sample_entities, sample_entities)
        
        assert metrics.precision == 1.0
        assert metrics.recall == 1.0
        assert metrics.f1_score == 1.0
        assert metrics.true_positives == 3
        assert metrics.false_positives == 0
        assert metrics.false_negatives == 0
    
    def test_evaluate_entities_no_match(self, evaluator, sample_entities):
        """Test evaluation with no matches."""
        predicted = [
            Entity(text="different@example.com", type="EMAIL", start=0, end=21)
        ]
        
        metrics = evaluator.evaluate_entities(predicted, sample_entities)
        
        assert metrics.precision == 0.0
        assert metrics.recall == 0.0
        assert metrics.f1_score == 0.0
        assert metrics.true_positives == 0
        assert metrics.false_positives == 1
        assert metrics.false_negatives == 3
    
    def test_evaluate_entities_partial_match(self, evaluator):
        """Test evaluation with partial matches."""
        ground_truth = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
            Entity(text="555-1234", type="PHONE", start=20, end=28),
        ]
        
        predicted = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
        ]
        
        metrics = evaluator.evaluate_entities(predicted, ground_truth)
        
        assert metrics.precision == 1.0
        assert metrics.recall == 0.5
        assert 0.6 < metrics.f1_score < 0.7
        assert metrics.true_positives == 1
        assert metrics.false_positives == 0
        assert metrics.false_negatives == 1
    
    def test_evaluate_relations_perfect_match(self, evaluator, sample_relations):
        """Test relation evaluation with perfect match."""
        metrics = evaluator.evaluate_relations(sample_relations, sample_relations)
        
        assert metrics.precision == 1.0
        assert metrics.recall == 1.0
        assert metrics.f1_score == 1.0
    
    def test_evaluate_relations_no_match(self, evaluator):
        """Test relation evaluation with no matches."""
        e1 = Entity(text="Alice", type="PERSON", start=0, end=5)
        e2 = Entity(text="Corp B", type="COMPANY", start=10, end=16)
        
        predicted = [
            Relation(subject=e1, predicate="WORKS_FOR", object=e2, confidence=0.8)
        ]
        
        e3 = Entity(text="Bob", type="PERSON", start=0, end=3)
        e4 = Entity(text="Corp C", type="COMPANY", start=10, end=16)
        
        ground_truth = [
            Relation(subject=e3, predicate="WORKS_FOR", object=e4, confidence=0.9)
        ]
        
        metrics = evaluator.evaluate_relations(predicted, ground_truth)
        
        assert metrics.precision == 0.0
        assert metrics.recall == 0.0
        assert metrics.f1_score == 0.0
    
    def test_evaluate_by_type(self, evaluator):
        """Test evaluation by entity type."""
        ground_truth = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
            Entity(text="jane@example.com", type="EMAIL", start=20, end=37),
            Entity(text="555-1234", type="PHONE", start=40, end=48),
        ]
        
        predicted = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
            Entity(text="555-1234", type="PHONE", start=40, end=48),
        ]
        
        metrics_by_type = evaluator.evaluate_by_type(predicted, ground_truth)
        
        assert "EMAIL" in metrics_by_type
        assert "PHONE" in metrics_by_type
        
        # EMAIL should have partial recall
        assert metrics_by_type["EMAIL"].recall == 0.5
        
        # PHONE should be perfect
        assert metrics_by_type["PHONE"].precision == 1.0
        assert metrics_by_type["PHONE"].recall == 1.0
    
    def test_generate_report(self, evaluator, sample_entities, sample_relations):
        """Test report generation."""
        entity_metrics = evaluator.evaluate_entities(sample_entities, sample_entities)
        relation_metrics = evaluator.evaluate_relations(sample_relations, sample_relations)
        
        report = evaluator.generate_report(entity_metrics, relation_metrics)
        
        assert 'overall' in report
        assert 'entities' in report['overall']
        assert 'relations' in report['overall']
        assert 'summary' in report
        assert 'avg_entity_f1' in report['summary']
        assert 'avg_relation_f1' in report['summary']
        assert 'overall_f1' in report['summary']
    
    def test_generate_report_with_types(self, evaluator):
        """Test report generation with type breakdowns."""
        ground_truth = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17),
            Entity(text="555-1234", type="PHONE", start=20, end=28),
        ]
        
        entity_metrics = evaluator.evaluate_entities(ground_truth, ground_truth)
        relation_metrics = EvaluationMetrics(
            precision=1.0, recall=1.0, f1_score=1.0,
            true_positives=1, false_positives=0, false_negatives=0
        )
        entity_type_metrics = evaluator.evaluate_by_type(ground_truth, ground_truth)
        
        report = evaluator.generate_report(
            entity_metrics, relation_metrics, entity_type_metrics
        )
        
        assert 'by_entity_type' in report
        assert 'EMAIL' in report['by_entity_type']
        assert 'PHONE' in report['by_entity_type']
    
    def test_metrics_to_dict(self, evaluator, sample_entities):
        """Test metrics serialization."""
        metrics = evaluator.evaluate_entities(sample_entities, sample_entities)
        metrics_dict = metrics.to_dict()
        
        assert 'precision' in metrics_dict
        assert 'recall' in metrics_dict
        assert 'f1_score' in metrics_dict
        assert 'true_positives' in metrics_dict
        assert 'false_positives' in metrics_dict
        assert 'false_negatives' in metrics_dict
    
    def test_save_report(self, evaluator, sample_entities, sample_relations, tmp_path):
        """Test saving report to file."""
        entity_metrics = evaluator.evaluate_entities(sample_entities, sample_entities)
        relation_metrics = evaluator.evaluate_relations(sample_relations, sample_relations)
        
        report = evaluator.generate_report(entity_metrics, relation_metrics)
        
        report_file = tmp_path / "test_report.json"
        evaluator.save_report(report, str(report_file))
        
        assert report_file.exists()
        
        import json
        with open(report_file, 'r') as f:
            loaded_report = json.load(f)
        
        assert loaded_report == report
    
    def test_compare_results(self, evaluator, sample_entities):
        """Test comparing two results."""
        metrics1 = evaluator.evaluate_entities(sample_entities, sample_entities)
        
        predicted2 = sample_entities[:2]  # Partial match
        metrics2 = evaluator.evaluate_entities(predicted2, sample_entities)
        
        relation_metrics = EvaluationMetrics(
            precision=1.0, recall=1.0, f1_score=1.0,
            true_positives=0, false_positives=0, false_negatives=0
        )
        
        report1 = evaluator.generate_report(metrics1, relation_metrics)
        report2 = evaluator.generate_report(metrics2, relation_metrics)
        
        comparison = evaluator.compare_results(report1, report2, "Model A", "Model B")
        
        assert 'models' in comparison
        assert 'entity_comparison' in comparison
        assert 'relation_comparison' in comparison
        assert 'difference' in comparison['entity_comparison']
    
    def test_exact_match_evaluator(self, exact_evaluator):
        """Test exact match evaluation."""
        ground_truth = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17)
        ]
        
        # Exact match
        predicted_exact = [
            Entity(text="john@example.com", type="EMAIL", start=0, end=17)
        ]
        
        metrics = exact_evaluator.evaluate_entities(predicted_exact, ground_truth)
        assert metrics.precision == 1.0
        assert metrics.recall == 1.0
        
        # Different position (overlap but not exact)
        predicted_diff = [
            Entity(text="john@example.com", type="EMAIL", start=1, end=18)
        ]
        
        metrics = exact_evaluator.evaluate_entities(predicted_diff, ground_truth)
        assert metrics.precision == 0.0
        assert metrics.recall == 0.0
    
    def test_empty_predictions(self, evaluator, sample_entities):
        """Test evaluation with empty predictions."""
        metrics = evaluator.evaluate_entities([], sample_entities)
        
        assert metrics.precision == 0.0
        assert metrics.recall == 0.0
        assert metrics.f1_score == 0.0
        assert metrics.true_positives == 0
        assert metrics.false_positives == 0
        assert metrics.false_negatives == len(sample_entities)
    
    def test_empty_ground_truth(self, evaluator, sample_entities):
        """Test evaluation with empty ground truth."""
        metrics = evaluator.evaluate_entities(sample_entities, [])
        
        assert metrics.precision == 0.0
        assert metrics.recall == 0.0
        assert metrics.f1_score == 0.0
        assert metrics.true_positives == 0
        assert metrics.false_positives == len(sample_entities)
        assert metrics.false_negatives == 0
