"""
Unit tests for Pipeline module.
"""

import pytest
import json
from src.pipeline import Pipeline
from src.entity_extractor import Entity
from src.relation_extractor import Relation


class TestPipeline:
    """Test cases for Pipeline class."""
    
    @pytest.fixture
    def pipeline(self):
        """Create a Pipeline instance."""
        return Pipeline()
    
    @pytest.fixture
    def sample_text(self):
        """Sample text for testing."""
        return """
        Dr. Sarah Johnson works for DataTech Corp. in Austin, TX.
        She can be contacted at sarah.j@datatech.com or 512-555-9876.
        DataTech Corp. was founded in 2015.
        """
    
    def test_process_text(self, pipeline, sample_text):
        """Test text processing."""
        results = pipeline.process_text(sample_text)
        
        assert 'entities' in results
        assert 'relations' in results
        assert 'metadata' in results
        assert isinstance(results['entities'], list)
        assert isinstance(results['relations'], list)
        assert 'entity_count' in results['metadata']
        assert 'relation_count' in results['metadata']
        assert 'text_length' in results['metadata']
    
    def test_process_empty_text(self, pipeline):
        """Test processing empty text."""
        results = pipeline.process_text("")
        
        assert results['metadata']['entity_count'] == 0
        assert results['metadata']['relation_count'] == 0
        assert results['metadata']['text_length'] == 0
    
    def test_evaluate_predictions(self, pipeline):
        """Test prediction evaluation."""
        predicted = {
            'entities': [
                {'text': 'john@example.com', 'type': 'EMAIL', 'start': 0, 'end': 17, 'confidence': 0.9}
            ],
            'relations': []
        }
        
        ground_truth = {
            'entities': [
                {'text': 'john@example.com', 'type': 'EMAIL', 'start': 0, 'end': 17, 'confidence': 1.0}
            ],
            'relations': []
        }
        
        report = pipeline.evaluate_predictions(predicted, ground_truth)
        
        assert 'overall' in report
        assert 'summary' in report
        assert report['overall']['entities']['f1_score'] == 1.0
    
    def test_evaluate_with_relations(self, pipeline):
        """Test evaluation with relations."""
        e1_dict = {'text': 'John', 'type': 'PERSON', 'start': 0, 'end': 4, 'confidence': 1.0}
        e2_dict = {'text': 'Corp', 'type': 'COMPANY', 'start': 10, 'end': 14, 'confidence': 1.0}
        
        predicted = {
            'entities': [e1_dict, e2_dict],
            'relations': [
                {
                    'subject': e1_dict,
                    'predicate': 'WORKS_FOR',
                    'object': e2_dict,
                    'confidence': 0.8,
                    'context': 'John works for Corp'
                }
            ]
        }
        
        ground_truth = {
            'entities': [e1_dict, e2_dict],
            'relations': [
                {
                    'subject': e1_dict,
                    'predicate': 'WORKS_FOR',
                    'object': e2_dict,
                    'confidence': 1.0,
                    'context': 'John works for Corp'
                }
            ]
        }
        
        report = pipeline.evaluate_predictions(predicted, ground_truth)
        
        assert report['overall']['relations']['f1_score'] == 1.0
    
    def test_run_batch_evaluation(self, pipeline, tmp_path):
        """Test batch evaluation."""
        test_data = [
            {
                'text': 'Contact john@example.com for info.',
                'ground_truth': {
                    'entities': [
                        {'text': 'john@example.com', 'type': 'EMAIL', 'start': 8, 'end': 25, 'confidence': 1.0}
                    ],
                    'relations': []
                }
            },
            {
                'text': 'Call 555-1234 today.',
                'ground_truth': {
                    'entities': [
                        {'text': '555-1234', 'type': 'PHONE', 'start': 5, 'end': 13, 'confidence': 1.0}
                    ],
                    'relations': []
                }
            }
        ]
        
        results = pipeline.run_batch_evaluation(test_data, str(tmp_path))
        
        assert 'num_samples' in results
        assert results['num_samples'] == 2
        assert 'aggregated_metrics' in results
        assert 'individual_results' in results
        assert len(results['individual_results']) == 2
        
        # Check that report file was created
        report_file = tmp_path / 'evaluation_report.json'
        assert report_file.exists()
    
    def test_metadata_correct(self, pipeline, sample_text):
        """Test that metadata is correctly computed."""
        results = pipeline.process_text(sample_text)
        
        assert results['metadata']['text_length'] == len(sample_text)
        assert results['metadata']['entity_count'] == len(results['entities'])
        assert results['metadata']['relation_count'] == len(results['relations'])
    
    def test_entity_extraction_in_pipeline(self, pipeline):
        """Test entity extraction through pipeline."""
        text = "Email me at test@example.com"
        results = pipeline.process_text(text)
        
        email_entities = [e for e in results['entities'] if e['type'] == 'EMAIL']
        assert len(email_entities) > 0
    
    def test_relation_extraction_in_pipeline(self, pipeline):
        """Test relation extraction through pipeline."""
        text = "Dr. Smith works for Tech Inc."
        results = pipeline.process_text(text)
        
        # Relations may or may not be found depending on entity detection
        assert 'relations' in results
        assert isinstance(results['relations'], list)
    
    def test_aggregated_metrics(self, pipeline, tmp_path):
        """Test aggregated metrics calculation."""
        test_data = [
            {
                'text': 'test1@example.com',
                'ground_truth': {
                    'entities': [
                        {'text': 'test1@example.com', 'type': 'EMAIL', 'start': 0, 'end': 17, 'confidence': 1.0}
                    ],
                    'relations': []
                }
            },
            {
                'text': 'test2@example.com',
                'ground_truth': {
                    'entities': [
                        {'text': 'test2@example.com', 'type': 'EMAIL', 'start': 0, 'end': 17, 'confidence': 1.0}
                    ],
                    'relations': []
                }
            }
        ]
        
        results = pipeline.run_batch_evaluation(test_data, str(tmp_path))
        
        assert 'entities' in results['aggregated_metrics']
        assert 'relations' in results['aggregated_metrics']
        assert 'f1_score' in results['aggregated_metrics']['entities']
        assert 'precision' in results['aggregated_metrics']['entities']
        assert 'recall' in results['aggregated_metrics']['entities']
    
    def test_empty_batch(self, pipeline, tmp_path):
        """Test batch evaluation with empty data."""
        results = pipeline.run_batch_evaluation([], str(tmp_path))
        
        assert results == {}
    
    def test_serialization(self, pipeline, sample_text):
        """Test that results can be serialized to JSON."""
        results = pipeline.process_text(sample_text)
        
        # Should be serializable
        json_str = json.dumps(results)
        assert json_str is not None
        
        # Should be deserializable
        loaded = json.loads(json_str)
        assert loaded == results
