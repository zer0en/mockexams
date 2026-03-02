@echo off
title AB-730 Quiz Server
color 0A

echo.
echo ========================================
echo   AB-730 Mock Exam Quiz Server
echo ========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please either:
    echo 1. Install Python from python.org
    echo 2. Or just double-click index.html to open in your browser
    echo.
    pause
    exit /b 1
)

echo Starting server on port 8000...
echo.
python server.py

if errorlevel 1 (
    echo.
    echo ERROR: Could not start server
    pause
)
