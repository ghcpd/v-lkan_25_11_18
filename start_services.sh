#!/bin/bash

echo "========================================"
echo "Starting Services"
echo "========================================"
echo ""

echo "[1/2] Starting Entity/Relation Extraction API..."
cd entity-relation-extraction
python3 start_server.py &
EXTRACTION_PID=$!
sleep 2

echo "[2/2] Starting Quote Generator Web Server..."
cd ../quote-generator
python3 -m http.server 8080 &
QUOTE_PID=$!
sleep 2

echo ""
echo "========================================"
echo "Services Started!"
echo "========================================"
echo ""
echo "Entity/Relation Extraction API: http://127.0.0.1:5000"
echo "Quote Generator: http://127.0.0.1:8080"
echo ""
echo "Press Ctrl+C to stop all services"
echo "========================================"

# Wait for user interrupt
trap "kill $EXTRACTION_PID $QUOTE_PID; exit" INT TERM
wait

