#!/usr/bin/env python3
"""
Start the web server for Entity/Relation Extraction API.
"""

import os
import sys
from app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))  # Changed to 5001 to avoid conflict
    host = os.environ.get('HOST', '127.0.0.1')
    
    print("=" * 60)
    print("Entity and Relation Extraction API Server")
    print("=" * 60)
    print(f"Server starting on http://{host}:{port}")
    print(f"\nEndpoints:")
    print(f"  - API Documentation: http://{host}:{port}/")
    print(f"  - Health Check: http://{host}:{port}/health")
    print(f"  - Extract: http://{host}:{port}/api/extract")
    print(f"  - Batch Extract: http://{host}:{port}/api/extract/batch")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(host=host, port=port, debug=False)

