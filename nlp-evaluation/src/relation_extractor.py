"""
Relation Extraction Module
Extracts relationships between entities in semi-structured text.
"""

import re
from typing import List, Dict, Tuple
from dataclasses import dataclass, asdict
from entity_extractor import Entity, EntityExtractor


@dataclass
class Relation:
    """Represents an extracted relation between entities."""
    subject: Entity
    predicate: str
    object: Entity
    confidence: float = 1.0
    context: str = ""

    def to_dict(self) -> Dict:
        """Convert relation to dictionary."""
        return {
            'subject': self.subject.to_dict(),
            'predicate': self.predicate,
            'object': self.object.to_dict(),
            'confidence': self.confidence,
            'context': self.context
        }


class RelationExtractor:
    """Extract relations between entities using pattern-based methods."""
    
    def __init__(self):
        """Initialize relation patterns."""
        self.relation_patterns = {
            'WORKS_FOR': [
                r'(?:works?\s+(?:for|at)|employed\s+(?:by|at)|position\s+at)',
                r'(?:employee\s+of|staff\s+at|member\s+of)'
            ],
            'LOCATED_IN': [
                r'(?:located\s+in|based\s+in|situated\s+in|in)',
                r'(?:headquarters\s+in|office\s+in)'
            ],
            'CONTACT': [
                r'(?:contact|reach|email|call|phone)',
                r'(?:can\s+be\s+reached\s+at)'
            ],
            'FOUNDED': [
                r'(?:founded|established|created|started)\s+(?:in|on)',
                r'(?:inception|founding)\s+(?:date|year)'
            ],
            'HAS_POSITION': [
                r'(?:is\s+(?:the|a)|serves\s+as|appointed\s+as)',
                r'(?:role\s+of|position\s+of|title\s+of)'
            ],
            'MANAGES': [
                r'(?:manages|supervises|oversees|leads)',
                r'(?:in\s+charge\s+of|responsible\s+for)'
            ],
            'OWNS': [
                r'(?:owns|possesses|has)',
                r'(?:owner\s+of|proprietor\s+of)'
            ],
            'PARTNER_OF': [
                r'(?:partner\s+(?:with|of)|collaboration\s+with)',
                r'(?:partnered\s+with|allied\s+with)'
            ]
        }
        
        self.entity_extractor = EntityExtractor()
    
    def extract(self, text: str, entities: List[Entity] = None) -> List[Relation]:
        """
        Extract relations from text.
        
        Args:
            text: Input text
            entities: Pre-extracted entities (if None, will extract)
            
        Returns:
            List of Relation objects
        """
        if entities is None:
            entities = self.entity_extractor.extract(text)
        
        relations = []
        
        # Extract relations between entity pairs
        for i, subject in enumerate(entities):
            for obj in entities[i+1:]:
                relation = self._find_relation(text, subject, obj)
                if relation:
                    relations.append(relation)
        
        return relations
    
    def _find_relation(self, text: str, subject: Entity, obj: Entity) -> Relation:
        """
        Find relation between two entities.
        
        Args:
            text: Full text
            subject: First entity
            obj: Second entity
            
        Returns:
            Relation object or None
        """
        # Get text between entities
        start = min(subject.end, obj.end)
        end = max(subject.start, obj.start)
        
        # Only check if entities are reasonably close (within 150 chars)
        if end - start > 150:
            return None
        
        between_text = text[start:end]
        
        # Check each relation type
        for relation_type, patterns in self.relation_patterns.items():
            for pattern in patterns:
                if re.search(pattern, between_text, re.IGNORECASE):
                    # Determine subject and object order
                    if subject.start < obj.start:
                        rel_subject, rel_object = subject, obj
                    else:
                        rel_subject, rel_object = obj, subject
                    
                    # Calculate confidence based on distance and pattern strength
                    confidence = self._calculate_relation_confidence(
                        subject, obj, pattern, between_text
                    )
                    
                    # Extract context (surrounding text)
                    context = self._extract_context(text, subject, obj)
                    
                    return Relation(
                        subject=rel_subject,
                        predicate=relation_type,
                        object=rel_object,
                        confidence=confidence,
                        context=context
                    )
        
        return None
    
    def _calculate_relation_confidence(
        self, 
        subject: Entity, 
        obj: Entity, 
        pattern: str,
        between_text: str
    ) -> float:
        """Calculate confidence score for a relation."""
        base_confidence = 0.7
        
        # Boost confidence for shorter distance
        distance = abs(subject.start - obj.start)
        if distance < 50:
            base_confidence += 0.15
        elif distance < 100:
            base_confidence += 0.10
        
        # Boost for exact pattern matches
        if re.match(pattern, between_text.strip(), re.IGNORECASE):
            base_confidence += 0.10
        
        # Consider entity confidence
        entity_conf = (subject.confidence + obj.confidence) / 2
        base_confidence = (base_confidence + entity_conf) / 2
        
        return min(base_confidence, 0.99)
    
    def _extract_context(self, text: str, subject: Entity, obj: Entity, window: int = 50) -> str:
        """Extract context around the relation."""
        start = max(0, min(subject.start, obj.start) - window)
        end = min(len(text), max(subject.end, obj.end) + window)
        return text[start:end].strip()
    
    def extract_typed_relations(
        self, 
        text: str, 
        relation_types: List[str],
        entities: List[Entity] = None
    ) -> List[Relation]:
        """
        Extract only specific types of relations.
        
        Args:
            text: Input text
            relation_types: List of relation types to extract
            entities: Pre-extracted entities
            
        Returns:
            List of filtered relations
        """
        all_relations = self.extract(text, entities)
        return [r for r in all_relations if r.predicate in relation_types]
    
    def get_entity_relations(self, entity: Entity, relations: List[Relation]) -> List[Relation]:
        """
        Get all relations involving a specific entity.
        
        Args:
            entity: Entity to find relations for
            relations: List of all relations
            
        Returns:
            List of relations involving the entity
        """
        return [
            r for r in relations 
            if r.subject.text == entity.text or r.object.text == entity.text
        ]
    
    def build_knowledge_graph(self, text: str) -> Dict:
        """
        Build a knowledge graph from extracted entities and relations.
        
        Args:
            text: Input text
            
        Returns:
            Dictionary representing the knowledge graph
        """
        entities = self.entity_extractor.extract(text)
        relations = self.extract(text, entities)
        
        graph = {
            'entities': [e.to_dict() for e in entities],
            'relations': [r.to_dict() for r in relations],
            'metadata': {
                'entity_count': len(entities),
                'relation_count': len(relations),
                'text_length': len(text)
            }
        }
        
        return graph
