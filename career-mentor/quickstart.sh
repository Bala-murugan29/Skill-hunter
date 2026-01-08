#!/bin/bash
# Career Readiness Mentor - Quick Start Script for Linux/Mac

echo "==============================================="
echo "Career Readiness Mentor - Quick Start"
echo "==============================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[1/5] Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created"
else
    echo "Virtual environment already exists"
fi

echo
echo "[2/5] Activating virtual environment..."
source venv/bin/activate

echo
echo "[3/5] Installing dependencies..."
pip install -r requirements.txt --quiet
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully"

echo
echo "[4/5] Checking configuration..."
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo
    echo "IMPORTANT: Please edit .env and add your Google AI API key"
    echo "Press Enter after you've updated the .env file..."
    read
fi

echo
echo "[5/5] Testing system..."
python scripts/test_setup.py
if [ $? -ne 0 ]; then
    echo
    echo "System test failed. Please check the errors above."
    exit 1
fi

echo
echo "==============================================="
echo "Setup Complete!"
echo "==============================================="
echo
echo "To initialize sample data, run:"
echo "  python scripts/init_data.py"
echo
echo "To start the application, run:"
echo "  streamlit run app.py"
echo
