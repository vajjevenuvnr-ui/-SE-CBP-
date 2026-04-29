#!/bin/bash
# Setup script for SmartSDLC

echo "🚀 SmartSDLC Setup Script"
echo "========================"

# Check Python version
echo "Checking Python version..."
python --version

# Create virtual environment
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate  # For Linux/Mac
# For Windows, use: venv\Scripts\activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create database
echo "Initializing database..."
python -c "from app import create_app; create_app()"

echo "✅ Setup complete!"
echo ""
echo "To start the server, run:"
echo "  source venv/bin/activate  # (Linux/Mac)"
echo "  python run.py"
