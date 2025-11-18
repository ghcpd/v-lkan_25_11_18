"""
Core entity and relation extraction module.
Handles extraction from semi-structured enterprise text.
"""

import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Entity:
    """Represents an extracted entity."""
    text: str
    label: str
    start: int
    end: int
    confidence: float = 1.0

    def to_dict(self) -> Dict:
        """Convert entity to dictionary."""
        return asdict(self)


@dataclass
class Relation:
    """Represents an extracted relation between entities."""
    head: str
    relation: str
    tail: str
    confidence: float = 1.0

    def to_dict(self) -> Dict:
        """Convert relation to dictionary."""
        return asdict(self)


class EntityExtractor:
    """Extracts entities from semi-structured enterprise text."""

    def __init__(self):
        """Initialize the entity extractor with patterns."""
        # Common enterprise entity patterns
        self.patterns = {
            'PERSON': [
                r'\b(?:Mr\.|Mrs\.|Ms\.|Dr\.|Prof\.)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?',
                r'\b[A-Z][a-z]+\s+[A-Z][a-z]+(?=\s|\.|,|$)',
            ],
            'ORGANIZATION': [
                r'\b[A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)*(?:\s+(?:Inc|LLC|Ltd|Corp|Corporation|Company|Co))\.?(?=\s|$|\.)',
                r'\b(?:The|A)\s+[A-Z][a-zA-Z]+(?:\s+[A-Z][a-zA-Z]+)*(?=\s|$|\.)',
            ],
            'EMAIL': [
                r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b',
            ],
            'PHONE': [
                r'\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b',
                r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
            ],
            'DATE': [
                r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
                r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}\b',
                r'\b\d{4}[-/]\d{2}[-/]\d{2}\b',
            ],
            'MONEY': [
                r'\$\d+(?:,\d{3})*(?:\.\d{2})?',
                r'\b\d+(?:,\d{3})*(?:\.\d{2})?\s*(?:USD|EUR|GBP|dollars?|euros?|pounds?)\b',
            ],
            'LOCATION': [
                r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*,\s*[A-Z]{2}\b',
                r'\b(?:New York|Los Angeles|Chicago|Houston|Phoenix|Philadelphia|San Antonio|San Diego|Dallas|San Jose)\b',
            ],
            'PRODUCT': [
                r'\b[A-Z][a-zA-Z0-9]+(?:\s+[A-Z][a-zA-Z0-9]+)*(?:\s+(?:v\d+\.\d+|Version\s+\d+))(?=\s|$|\.)',
            ],
        }

    def extract(self, text: str) -> List[Entity]:
        """
        Extract entities from text.
        
        Args:
            text: Input text to extract entities from
            
        Returns:
            List of extracted entities
        """
        entities = []
        seen_spans = set()

        # Process patterns in order of specificity (more specific first)
        # PERSON patterns should be checked before ORGANIZATION to avoid conflicts
        pattern_order = ['EMAIL', 'PHONE', 'DATE', 'MONEY', 'LOCATION', 'PERSON', 'ORGANIZATION', 'PRODUCT']
        
        for label in pattern_order:
            if label not in self.patterns:
                continue
            patterns = self.patterns[label]
            for pattern in patterns:
                # Use case-sensitive matching for PERSON and ORGANIZATION
                flags = 0 if label in ['PERSON', 'ORGANIZATION'] else re.IGNORECASE
                matches = re.finditer(pattern, text, flags)
                for match in matches:
                    span = (match.start(), match.end())
                    if span not in seen_spans:
                        seen_spans.add(span)
                        entity = Entity(
                            text=match.group(),
                            label=label,
                            start=match.start(),
                            end=match.end(),
                            confidence=0.9
                        )
                        entities.append(entity)

        # Remove overlapping entities (keep longer ones)
        entities = self._remove_overlaps(entities)
        return sorted(entities, key=lambda e: e.start)

    def _remove_overlaps(self, entities: List[Entity]) -> List[Entity]:
        """Remove overlapping entities, keeping the longer ones."""
        if not entities:
            return []

        # Sort by length (descending) then by start position
        sorted_entities = sorted(entities, key=lambda e: (e.end - e.start, -e.start), reverse=True)
        non_overlapping = []

        for entity in sorted_entities:
            overlaps = False
            for existing in non_overlapping:
                if not (entity.end <= existing.start or entity.start >= existing.end):
                    overlaps = True
                    break
            if not overlaps:
                non_overlapping.append(entity)

        return sorted(non_overlapping, key=lambda e: e.start)


class RelationExtractor:
    """Extracts relations between entities from text."""

    def __init__(self):
        """Initialize the relation extractor."""
        # Common relation patterns
        self.relation_patterns = {
            'WORKS_FOR': [
                r'(\w+(?:\s+\w+)*)\s+(?:works?\s+for|employed\s+by|employee\s+of)\s+(\w+(?:\s+\w+)*)',
                r'(\w+(?:\s+\w+)*)\s+at\s+(\w+(?:\s+\w+)*)',
            ],
            'LOCATED_IN': [
                r'(\w+(?:\s+\w+)*)\s+(?:located\s+in|based\s+in|situated\s+in)\s+(\w+(?:\s+\w+)*)',
            ],
            'CONTACT': [
                r'(\w+(?:\s+\w+)*)\s+(?:contact|email|reach|call)\s+(\w+(?:\s+\w+)*)',
                r'(\w+(?:\s+\w+)*)\s+(?:@|email:)\s+(\w+(?:\s+\w+)*)',
            ],
            'MANAGES': [
                r'(\w+(?:\s+\w+)*)\s+(?:manages?|supervises?|leads?)\s+(\w+(?:\s+\w+)*)',
            ],
            'OWNS': [
                r'(\w+(?:\s+\w+)*)\s+(?:owns?|possesses?)\s+(\w+(?:\s+\w+)*)',
            ],
            'COLLABORATES_WITH': [
                r'(\w+(?:\s+\w+)*)\s+(?:collaborates?\s+with|partners?\s+with|works?\s+with)\s+(\w+(?:\s+\w+)*)',
            ],
        }

    def extract(self, text: str, entities: List[Entity]) -> List[Relation]:
        """
        Extract relations from text using entities.
        
        Args:
            text: Input text
            entities: List of extracted entities
            
        Returns:
            List of extracted relations
        """
        relations = []
        
        # Create entity lookup by text
        entity_map = {}
        for entity in entities:
            normalized_text = entity.text.lower().strip()
            if normalized_text not in entity_map:
                entity_map[normalized_text] = []
            entity_map[normalized_text].append(entity)

        # Extract relations using patterns
        for relation_type, patterns in self.relation_patterns.items():
            for pattern in patterns:
                matches = re.finditer(pattern, text, re.IGNORECASE)
                for match in matches:
                    head_text = match.group(1).strip()
                    tail_text = match.group(2).strip()
                    
                    # Find matching entities
                    head_entities = self._find_matching_entities(head_text, entity_map)
                    tail_entities = self._find_matching_entities(tail_text, entity_map)
                    
                    if head_entities and tail_entities:
                        # Create relation between first matching entities
                        relation = Relation(
                            head=head_entities[0].text,
                            relation=relation_type,
                            tail=tail_entities[0].text,
                            confidence=0.8
                        )
                        relations.append(relation)

        # Extract relations based on entity proximity and context
        relations.extend(self._extract_proximity_relations(text, entities))

        return relations

    def _find_matching_entities(self, text: str, entity_map: Dict) -> List[Entity]:
        """Find entities matching the given text."""
        normalized = text.lower().strip()
        matches = []
        
        # Exact match
        if normalized in entity_map:
            matches.extend(entity_map[normalized])
        
        # Partial match
        for entity_text, entity_list in entity_map.items():
            if normalized in entity_text or entity_text in normalized:
                matches.extend(entity_list)
        
        return matches

    def _extract_proximity_relations(self, text: str, entities: List[Entity]) -> List[Relation]:
        """Extract relations based on entity proximity in text."""
        relations = []
        
        # Group entities by type
        persons = [e for e in entities if e.label == 'PERSON']
        organizations = [e for e in entities if e.label == 'ORGANIZATION']
        locations = [e for e in entities if e.label == 'LOCATION']
        emails = [e for e in entities if e.label == 'EMAIL']
        
        # Extract PERSON-ORGANIZATION relations (within 50 chars)
        for person in persons:
            for org in organizations:
                if abs(person.start - org.start) < 50:
                    relations.append(Relation(
                        head=person.text,
                        relation='WORKS_FOR',
                        tail=org.text,
                        confidence=0.6
                    ))
        
        # Extract PERSON-EMAIL relations
        for person in persons:
            for email in emails:
                if abs(person.start - email.start) < 30:
                    relations.append(Relation(
                        head=person.text,
                        relation='CONTACT',
                        tail=email.text,
                        confidence=0.7
                    ))
        
        # Extract ORGANIZATION-LOCATION relations
        for org in organizations:
            for loc in locations:
                if abs(org.start - loc.start) < 50:
                    relations.append(Relation(
                        head=org.text,
                        relation='LOCATED_IN',
                        tail=loc.text,
                        confidence=0.6
                    ))
        
        return relations


class ExtractionPipeline:
    """Complete pipeline for entity and relation extraction."""

    def __init__(self):
        """Initialize the extraction pipeline."""
        self.entity_extractor = EntityExtractor()
        self.relation_extractor = RelationExtractor()

    def process(self, text: str) -> Dict:
        """
        Process text and extract entities and relations.
        
        Args:
            text: Input text to process
            
        Returns:
            Dictionary containing entities and relations
        """
        entities = self.entity_extractor.extract(text)
        relations = self.relation_extractor.extract(text, entities)
        
        return {
            'text': text,
            'entities': [e.to_dict() for e in entities],
            'relations': [r.to_dict() for r in relations],
            'timestamp': datetime.now().isoformat()
        }

