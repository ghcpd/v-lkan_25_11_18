"""Package initialization."""

__version__ = "1.0.0"
__author__ = "NLP Evaluation Team"

from .entity_extractor import EntityExtractor, Entity
from .relation_extractor import RelationExtractor, Relation
from .evaluator import Evaluator, EvaluationMetrics
from .pipeline import Pipeline

__all__ = [
    'EntityExtractor',
    'Entity',
    'RelationExtractor',
    'Relation',
    'Evaluator',
    'EvaluationMetrics',
    'Pipeline'
]
