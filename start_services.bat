@echo off
echo ========================================
echo Starting Services
echo ========================================
echo.

echo [1/2] Starting Entity/Relation Extraction API...
cd entity-relation-extraction
start "Entity Extraction API" D:/package/venv310/Scripts/python.exe start_server.py
timeout /t 2 /nobreak >nul

echo [2/2] Starting Quote Generator Web Server...
cd ..\quote-generator
start "Quote Generator" D:/package/venv310/Scripts/python.exe -m http.server 8080
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo Services Started!
echo ========================================
echo.
echo Entity/Relation Extraction API: http://127.0.0.1:5000
echo Quote Generator: http://127.0.0.1:8080
echo.
echo Press any key to exit...
pause >nul

