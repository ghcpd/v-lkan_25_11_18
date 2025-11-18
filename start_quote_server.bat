@echo off
echo Starting Quote Generator Server...
cd /d "%~dp0quote-generator"
echo Current directory: %CD%
echo Starting HTTP server on port 8080...
echo.
echo Open your browser and go to: http://127.0.0.1:8080/index.html
echo.
echo Press Ctrl+C to stop the server
echo.
D:/package/venv310/Scripts/python.exe -m http.server 8080

