@echo off
chcp 65001 >nul
echo ========================================
echo Starting All Services
echo ========================================
echo.

echo [1/2] Starting Entity/Relation Extraction API on port 5001...
start "Entity Extraction API - Port 5001" cmd /k "cd /d %~dp0entity-relation-extraction && D:/package/venv310/Scripts/python.exe start_server.py"
timeout /t 2 /nobreak >nul

echo [2/2] Starting Quote Generator Web Server on port 8080...
start "Quote Generator - Port 8080" cmd /k "cd /d %~dp0quote-generator && D:/package/venv310/Scripts/python.exe -m http.server 8080"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo Services Started!
echo ========================================
echo.
echo Entity/Relation Extraction API: http://127.0.0.1:5001
echo Quote Generator: http://127.0.0.1:8080/index.html
echo.
echo Both services are running in separate windows.
echo Close those windows to stop the services.
echo.
pause

