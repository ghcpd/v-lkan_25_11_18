#!/usr/bin/env python3
"""
Web API service for Entity and Relation Extraction.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from src.extractor import ExtractionPipeline
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize the extraction pipeline
pipeline = ExtractionPipeline()


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Entity and Relation Extraction API'
    }), 200


@app.route('/api/extract', methods=['POST'])
def extract():
    """
    Extract entities and relations from text.
    
    Request body:
    {
        "text": "Your text here..."
    }
    
    Response:
    {
        "text": "...",
        "entities": [...],
        "relations": [...],
        "timestamp": "..."
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'Missing required field: text'
            }), 400
        
        text = data['text']
        if not isinstance(text, str) or len(text.strip()) == 0:
            return jsonify({
                'error': 'Text must be a non-empty string'
            }), 400
        
        # Process the text
        result = pipeline.process(text)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/api/extract/batch', methods=['POST'])
def extract_batch():
    """
    Extract entities and relations from multiple texts.
    
    Request body:
    {
        "texts": ["text1", "text2", ...]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({
                'error': 'Missing required field: texts'
            }), 400
        
        texts = data['texts']
        if not isinstance(texts, list):
            return jsonify({
                'error': 'texts must be a list'
            }), 400
        
        results = []
        for text in texts:
            if isinstance(text, str) and len(text.strip()) > 0:
                result = pipeline.process(text)
                results.append(result)
        
        return jsonify({
            'results': results,
            'count': len(results)
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/', methods=['GET'])
def index():
    """API documentation."""
    return jsonify({
        'service': 'Entity and Relation Extraction API',
        'version': '1.0.0',
        'endpoints': {
            'GET /health': 'Health check',
            'POST /api/extract': 'Extract entities and relations from text',
            'POST /api/extract/batch': 'Extract from multiple texts',
        },
        'example_request': {
            'url': '/api/extract',
            'method': 'POST',
            'body': {
                'text': 'John Smith works for Acme Corporation located in New York, NY.'
            }
        }
    }), 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))  # Changed to 5001 to avoid conflict
    host = os.environ.get('HOST', '0.0.0.0')
    print(f"Starting Entity/Relation Extraction API server on http://{host}:{port}")
    print(f"API Documentation: http://{host}:{port}/")
    print(f"Health Check: http://{host}:{port}/health")
    app.run(host=host, port=port, debug=True)

