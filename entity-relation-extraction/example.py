#!/usr/bin/env python3
"""
Example usage of the Entity and Relation Extraction Pipeline.
"""

from src.extractor import ExtractionPipeline
import json

def main():
    """Example usage of the extraction pipeline."""
    
    # Initialize the pipeline
    pipeline = ExtractionPipeline()
    
    # Example enterprise text
    sample_texts = [
        """
        John Smith works for Acme Corporation located in New York, NY.
        Contact him at john.smith@acme.com or call (555) 123-4567.
        The meeting is scheduled for 12/25/2024 with a budget of $50,000.
        """,
        """
        Dr. Jane Doe is the CEO of Tech Inc. She manages a team of 50 employees.
        The company is based in San Francisco, CA. Email: jane.doe@techinc.com
        """,
        """
        Microsoft Corporation announced a partnership with OpenAI.
        The deal is worth $10,000,000 and will be finalized on January 15, 2024.
        Contact: press@microsoft.com, Phone: (425) 882-8080
        """
    ]
    
    print("=" * 70)
    print("Entity and Relation Extraction - Example Usage")
    print("=" * 70)
    
    for i, text in enumerate(sample_texts, 1):
        print(f"\n--- Example {i} ---")
        print(f"Input Text:\n{text.strip()}\n")
        
        # Process the text
        result = pipeline.process(text)
        
        # Display entities
        print(f"Extracted {len(result['entities'])} entities:")
        for entity in result['entities']:
            print(f"  - {entity['label']}: '{entity['text']}' "
                  f"(confidence: {entity['confidence']:.2f})")
        
        # Display relations
        print(f"\nExtracted {len(result['relations'])} relations:")
        for relation in result['relations']:
            print(f"  - {relation['head']} --[{relation['relation']}]--> "
                  f"{relation['tail']} (confidence: {relation['confidence']:.2f})")
        
        # Save to JSON (optional)
        output_file = f"data/output/example_{i}_result.json"
        import os
        os.makedirs("data/output", exist_ok=True)
        with open(output_file, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"\nResults saved to: {output_file}")
        print("-" * 70)

if __name__ == '__main__':
    main()

