@echo off
REM Career Readiness Mentor - Quick Start Script for Windows

echo ===============================================
echo Career Readiness Mentor - Quick Start
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

echo.
echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/5] Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully

echo.
echo [4/5] Checking configuration...
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env and add your Google AI API key
    echo Press any key after you've updated the .env file...
    pause
)

echo.
echo [5/5] Testing system...
python scripts\test_setup.py
if errorlevel 1 (
    echo.
    echo System test failed. Please check the errors above.
    pause
    exit /b 1
)

echo.
echo ===============================================
echo Setup Complete!
echo ===============================================
echo.
echo To initialize sample data, run:
echo   python scripts\init_data.py
echo.
echo To start the application, run:
echo   streamlit run app.py
echo.
pause
