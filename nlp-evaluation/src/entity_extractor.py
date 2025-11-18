"""
Entity Extraction Module
Extracts named entities from semi-structured enterprise text.
"""

import re
from typing import List, Dict, Tuple
from dataclasses import dataclass, asdict


@dataclass
class Entity:
    """Represents an extracted entity."""
    text: str
    type: str
    start: int
    end: int
    confidence: float = 1.0

    def to_dict(self) -> Dict:
        """Convert entity to dictionary."""
        return asdict(self)


class EntityExtractor:
    """Extract entities from text using pattern-based and rule-based methods."""
    
    def __init__(self):
        """Initialize entity patterns."""
        self.patterns = {
            'EMAIL': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'PHONE': r'\b(?:\+?1[-.]?)?\(?([0-9]{3})\)?[-.]?([0-9]{3})[-.]?([0-9]{4})\b',
            'DATE': r'\b(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{4}[-/]\d{1,2}[-/]\d{1,2}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b',
            'URL': r'https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)',
            'CURRENCY': r'\$\s*\d+(?:,\d{3})*(?:\.\d{2})?|\d+(?:,\d{3})*(?:\.\d{2})?\s*(?:USD|EUR|GBP)',
            'PERSON': r'\b(?:Mr\.|Mrs\.|Ms\.|Dr\.|Prof\.)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b',
            'COMPANY': r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:Inc\.|LLC|Corp\.|Ltd\.|Co\.|Corporation|Company)\b',
            'LOCATION': r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*,\s*[A-Z]{2}\b',
            'SSN': r'\b\d{3}-\d{2}-\d{4}\b',
            'ZIPCODE': r'\b\d{5}(?:-\d{4})?\b',
        }
        
    def extract(self, text: str, entity_types: List[str] = None) -> List[Entity]:
        """
        Extract entities from text.
        
        Args:
            text: Input text to extract entities from
            entity_types: List of entity types to extract (None = all types)
            
        Returns:
            List of Entity objects
        """
        if entity_types is None:
            entity_types = list(self.patterns.keys())
            
        entities = []
        
        for entity_type in entity_types:
            if entity_type not in self.patterns:
                continue
                
            pattern = self.patterns[entity_type]
            for match in re.finditer(pattern, text, re.IGNORECASE):
                entity = Entity(
                    text=match.group(0),
                    type=entity_type,
                    start=match.start(),
                    end=match.end(),
                    confidence=self._calculate_confidence(match.group(0), entity_type)
                )
                entities.append(entity)
        
        # Sort by start position
        entities.sort(key=lambda x: x.start)
        
        # Remove overlapping entities (keep higher confidence)
        entities = self._remove_overlaps(entities)
        
        return entities
    
    def _calculate_confidence(self, text: str, entity_type: str) -> float:
        """Calculate confidence score for an entity match."""
        # Simple confidence based on text length and pattern complexity
        base_confidence = 0.8
        
        # Boost confidence for exact format matches
        if entity_type == 'EMAIL' and '@' in text and '.' in text.split('@')[1]:
            return 0.95
        elif entity_type == 'PHONE' and len(re.sub(r'\D', '', text)) == 10:
            return 0.95
        elif entity_type == 'SSN' and re.match(r'^\d{3}-\d{2}-\d{4}$', text):
            return 0.98
        elif entity_type == 'URL' and text.startswith(('http://', 'https://')):
            return 0.95
            
        return base_confidence
    
    def _remove_overlaps(self, entities: List[Entity]) -> List[Entity]:
        """Remove overlapping entities, keeping higher confidence ones."""
        if not entities:
            return entities
            
        result = []
        last_end = -1
        
        # Sort by confidence (descending) then by start position
        sorted_entities = sorted(entities, key=lambda x: (-x.confidence, x.start))
        
        # Track used positions
        used_positions = set()
        
        for entity in sorted_entities:
            positions = set(range(entity.start, entity.end))
            if not positions.intersection(used_positions):
                result.append(entity)
                used_positions.update(positions)
        
        # Re-sort by start position
        result.sort(key=lambda x: x.start)
        
        return result
    
    def extract_by_context(self, text: str, context_keywords: List[str]) -> List[Entity]:
        """
        Extract entities that appear near specific context keywords.
        
        Args:
            text: Input text
            context_keywords: Keywords to search for context
            
        Returns:
            List of entities found near keywords
        """
        all_entities = self.extract(text)
        context_entities = []
        
        for keyword in context_keywords:
            keyword_positions = [m.start() for m in re.finditer(re.escape(keyword), text, re.IGNORECASE)]
            
            for entity in all_entities:
                for pos in keyword_positions:
                    # Check if entity is within 100 characters of keyword
                    if abs(entity.start - pos) <= 100:
                        if entity not in context_entities:
                            context_entities.append(entity)
                        break
        
        return context_entities
