"""
Unit tests for Entity Extractor module.
"""

import pytest
from src.entity_extractor import EntityExtractor, Entity


class TestEntityExtractor:
    """Test cases for EntityExtractor class."""
    
    @pytest.fixture
    def extractor(self):
        """Create an EntityExtractor instance."""
        return EntityExtractor()
    
    @pytest.fixture
    def sample_text(self):
        """Sample text for testing."""
        return """
        Contact Dr. Jane Doe at jane.doe@company.com or call 555-123-4567.
        The meeting is scheduled for 12/25/2023 at our office in Boston, MA.
        Visit our website at https://www.company.com for more information.
        Total cost: $1,234.56 USD.
        Employee ID: 123-45-6789
        ZIP: 02101
        """
    
    def test_extract_email(self, extractor, sample_text):
        """Test email extraction."""
        entities = extractor.extract(sample_text, ['EMAIL'])
        
        assert len(entities) > 0
        email_entities = [e for e in entities if e.type == 'EMAIL']
        assert len(email_entities) == 1
        assert 'jane.doe@company.com' in email_entities[0].text
    
    def test_extract_phone(self, extractor, sample_text):
        """Test phone number extraction."""
        entities = extractor.extract(sample_text, ['PHONE'])
        
        assert len(entities) > 0
        phone_entities = [e for e in entities if e.type == 'PHONE']
        assert len(phone_entities) >= 1
        assert '555-123-4567' in phone_entities[0].text
    
    def test_extract_date(self, extractor, sample_text):
        """Test date extraction."""
        entities = extractor.extract(sample_text, ['DATE'])
        
        assert len(entities) > 0
        date_entities = [e for e in entities if e.type == 'DATE']
        assert len(date_entities) >= 1
    
    def test_extract_url(self, extractor, sample_text):
        """Test URL extraction."""
        entities = extractor.extract(sample_text, ['URL'])
        
        assert len(entities) > 0
        url_entities = [e for e in entities if e.type == 'URL']
        assert len(url_entities) == 1
        assert 'https://www.company.com' in url_entities[0].text
    
    def test_extract_currency(self, extractor, sample_text):
        """Test currency extraction."""
        entities = extractor.extract(sample_text, ['CURRENCY'])
        
        assert len(entities) > 0
        currency_entities = [e for e in entities if e.type == 'CURRENCY']
        assert len(currency_entities) >= 1
    
    def test_extract_person(self, extractor, sample_text):
        """Test person name extraction."""
        entities = extractor.extract(sample_text, ['PERSON'])
        
        assert len(entities) > 0
        person_entities = [e for e in entities if e.type == 'PERSON']
        assert len(person_entities) >= 1
        assert 'Dr. Jane Doe' in person_entities[0].text
    
    def test_extract_location(self, extractor, sample_text):
        """Test location extraction."""
        entities = extractor.extract(sample_text, ['LOCATION'])
        
        assert len(entities) > 0
        location_entities = [e for e in entities if e.type == 'LOCATION']
        assert len(location_entities) >= 1
    
    def test_extract_ssn(self, extractor, sample_text):
        """Test SSN extraction."""
        entities = extractor.extract(sample_text, ['SSN'])
        
        assert len(entities) > 0
        ssn_entities = [e for e in entities if e.type == 'SSN']
        assert len(ssn_entities) == 1
        assert '123-45-6789' in ssn_entities[0].text
    
    def test_extract_zipcode(self, extractor, sample_text):
        """Test zipcode extraction."""
        entities = extractor.extract(sample_text, ['ZIPCODE'])
        
        assert len(entities) > 0
        zip_entities = [e for e in entities if e.type == 'ZIPCODE']
        assert len(zip_entities) >= 1
    
    def test_extract_all(self, extractor, sample_text):
        """Test extracting all entity types."""
        entities = extractor.extract(sample_text)
        
        assert len(entities) > 0
        entity_types = set(e.type for e in entities)
        assert len(entity_types) > 3
    
    def test_entity_positions(self, extractor):
        """Test that entity positions are correct."""
        text = "Email me at test@example.com today."
        entities = extractor.extract(text, ['EMAIL'])
        
        assert len(entities) == 1
        entity = entities[0]
        assert text[entity.start:entity.end] == entity.text
    
    def test_confidence_scores(self, extractor, sample_text):
        """Test that confidence scores are assigned."""
        entities = extractor.extract(sample_text)
        
        for entity in entities:
            assert 0.0 <= entity.confidence <= 1.0
    
    def test_no_overlapping_entities(self, extractor):
        """Test that overlapping entities are removed."""
        text = "Call 555-123-4567 or 555-123-4567 today."
        entities = extractor.extract(text, ['PHONE'])
        
        # Should detect both instances
        assert len(entities) >= 1
        
        # No overlaps
        for i, e1 in enumerate(entities):
            for e2 in entities[i+1:]:
                assert e1.end <= e2.start or e2.end <= e1.start
    
    def test_empty_text(self, extractor):
        """Test extraction on empty text."""
        entities = extractor.extract("")
        assert len(entities) == 0
    
    def test_extract_by_context(self, extractor):
        """Test context-based extraction."""
        text = "Contact information: email is test@example.com and phone is 555-0123."
        entities = extractor.extract_by_context(text, ['contact', 'information'])
        
        assert len(entities) > 0
    
    def test_entity_to_dict(self, extractor):
        """Test entity serialization."""
        text = "Email: test@example.com"
        entities = extractor.extract(text, ['EMAIL'])
        
        assert len(entities) > 0
        entity_dict = entities[0].to_dict()
        
        assert 'text' in entity_dict
        assert 'type' in entity_dict
        assert 'start' in entity_dict
        assert 'end' in entity_dict
        assert 'confidence' in entity_dict
    
    def test_company_extraction(self, extractor):
        """Test company name extraction."""
        text = "I work at Tech Solutions Inc. in the city."
        entities = extractor.extract(text, ['COMPANY'])
        
        assert len(entities) > 0
        company_entities = [e for e in entities if e.type == 'COMPANY']
        assert len(company_entities) >= 1
    
    def test_multiple_emails(self, extractor):
        """Test extraction of multiple emails."""
        text = "Contact alice@company.com or bob@company.com"
        entities = extractor.extract(text, ['EMAIL'])
        
        assert len(entities) == 2
    
    def test_invalid_entity_type(self, extractor):
        """Test extraction with invalid entity type."""
        text = "Some text here"
        entities = extractor.extract(text, ['INVALID_TYPE'])
        
        assert len(entities) == 0
