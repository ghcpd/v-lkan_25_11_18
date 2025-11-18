"""
Unit tests for entity and relation extraction.
"""

import pytest
from src.extractor import (
    EntityExtractor,
    RelationExtractor,
    ExtractionPipeline,
    Entity,
    Relation
)


class TestEntityExtractor:
    """Test cases for EntityExtractor."""

    def test_extract_person(self):
        """Test extraction of person entities."""
        extractor = EntityExtractor()
        text = "John Smith works at Acme Corp. Dr. Jane Doe is the CEO."
        entities = extractor.extract(text)
        
        person_entities = [e for e in entities if e.label == 'PERSON']
        assert len(person_entities) >= 2
        assert any('John Smith' in e.text for e in person_entities)
        assert any('Jane Doe' in e.text for e in person_entities)

    def test_extract_organization(self):
        """Test extraction of organization entities."""
        extractor = EntityExtractor()
        text = "Acme Corporation and Tech Inc. are partners."
        entities = extractor.extract(text)
        
        org_entities = [e for e in entities if e.label == 'ORGANIZATION']
        assert len(org_entities) >= 1
        assert any('Acme' in e.text or 'Tech' in e.text for e in org_entities)

    def test_extract_email(self):
        """Test extraction of email entities."""
        extractor = EntityExtractor()
        text = "Contact us at info@example.com or support@company.org"
        entities = extractor.extract(text)
        
        email_entities = [e for e in entities if e.label == 'EMAIL']
        assert len(email_entities) >= 2
        assert any('info@example.com' in e.text for e in email_entities)
        assert any('support@company.org' in e.text for e in email_entities)

    def test_extract_phone(self):
        """Test extraction of phone number entities."""
        extractor = EntityExtractor()
        text = "Call us at (555) 123-4567 or 555-987-6543"
        entities = extractor.extract(text)
        
        phone_entities = [e for e in entities if e.label == 'PHONE']
        assert len(phone_entities) >= 1

    def test_extract_date(self):
        """Test extraction of date entities."""
        extractor = EntityExtractor()
        text = "Meeting scheduled for 12/25/2024 or January 15, 2024"
        entities = extractor.extract(text)
        
        date_entities = [e for e in entities if e.label == 'DATE']
        assert len(date_entities) >= 1

    def test_extract_money(self):
        """Test extraction of money entities."""
        extractor = EntityExtractor()
        text = "The budget is $1,000,000 or 50000 USD"
        entities = extractor.extract(text)
        
        money_entities = [e for e in entities if e.label == 'MONEY']
        assert len(money_entities) >= 1

    def test_extract_location(self):
        """Test extraction of location entities."""
        extractor = EntityExtractor()
        text = "Our office is in New York, NY and Los Angeles, CA"
        entities = extractor.extract(text)
        
        loc_entities = [e for e in entities if e.label == 'LOCATION']
        assert len(loc_entities) >= 1

    def test_no_overlapping_entities(self):
        """Test that overlapping entities are removed."""
        extractor = EntityExtractor()
        text = "John Smith"
        entities = extractor.extract(text)
        
        # Check for overlaps
        for i, e1 in enumerate(entities):
            for e2 in entities[i+1:]:
                assert e1.end <= e2.start or e1.start >= e2.end

    def test_empty_text(self):
        """Test extraction from empty text."""
        extractor = EntityExtractor()
        entities = extractor.extract("")
        assert entities == []


class TestRelationExtractor:
    """Test cases for RelationExtractor."""

    def test_extract_works_for(self):
        """Test extraction of WORKS_FOR relations."""
        extractor = RelationExtractor()
        text = "John Smith works for Acme Corp. Jane Doe is employed by Tech Inc."
        
        # Create mock entities
        entities = [
            Entity("John Smith", "PERSON", 0, 10),
            Entity("Acme Corp", "ORGANIZATION", 22, 31),
            Entity("Jane Doe", "PERSON", 33, 41),
            Entity("Tech Inc", "ORGANIZATION", 58, 66),
        ]
        
        relations = extractor.extract(text, entities)
        
        works_for = [r for r in relations if r.relation == 'WORKS_FOR']
        assert len(works_for) >= 1

    def test_extract_located_in(self):
        """Test extraction of LOCATED_IN relations."""
        extractor = RelationExtractor()
        text = "Acme Corp is located in New York, NY"
        
        entities = [
            Entity("Acme Corp", "ORGANIZATION", 0, 9),
            Entity("New York, NY", "LOCATION", 25, 37),
        ]
        
        relations = extractor.extract(text, entities)
        
        located_in = [r for r in relations if r.relation == 'LOCATED_IN']
        assert len(located_in) >= 1

    def test_extract_contact(self):
        """Test extraction of CONTACT relations."""
        extractor = RelationExtractor()
        text = "John Smith contact info@example.com"
        
        entities = [
            Entity("John Smith", "PERSON", 0, 10),
            Entity("info@example.com", "EMAIL", 18, 34),
        ]
        
        relations = extractor.extract(text, entities)
        
        contact = [r for r in relations if r.relation == 'CONTACT']
        assert len(contact) >= 1

    def test_proximity_relations(self):
        """Test extraction of relations based on entity proximity."""
        extractor = RelationExtractor()
        text = "John Smith at Acme Corp in New York"
        
        entities = [
            Entity("John Smith", "PERSON", 0, 10),
            Entity("Acme Corp", "ORGANIZATION", 14, 23),
            Entity("New York", "LOCATION", 27, 36),
        ]
        
        relations = extractor.extract(text, entities)
        assert len(relations) >= 1


class TestExtractionPipeline:
    """Test cases for ExtractionPipeline."""

    def test_full_pipeline(self):
        """Test the complete extraction pipeline."""
        pipeline = ExtractionPipeline()
        text = """
        John Smith works for Acme Corporation located in New York, NY.
        Contact him at john.smith@acme.com or call (555) 123-4567.
        The meeting is scheduled for 12/25/2024 with a budget of $50,000.
        """
        
        result = pipeline.process(text)
        
        assert 'entities' in result
        assert 'relations' in result
        assert 'text' in result
        assert 'timestamp' in result
        assert len(result['entities']) > 0
        assert isinstance(result['entities'], list)
        assert isinstance(result['relations'], list)

    def test_pipeline_entities_structure(self):
        """Test that pipeline returns entities in correct structure."""
        pipeline = ExtractionPipeline()
        text = "John Smith works at Acme Corp."
        result = pipeline.process(text)
        
        if result['entities']:
            entity = result['entities'][0]
            assert 'text' in entity
            assert 'label' in entity
            assert 'start' in entity
            assert 'end' in entity

    def test_pipeline_relations_structure(self):
        """Test that pipeline returns relations in correct structure."""
        pipeline = ExtractionPipeline()
        text = "John Smith works for Acme Corp located in New York"
        result = pipeline.process(text)
        
        if result['relations']:
            relation = result['relations'][0]
            assert 'head' in relation
            assert 'relation' in relation
            assert 'tail' in relation
            assert 'confidence' in relation


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

