@echo off
REM Setup script for SmartSDLC (Windows)

echo 🚀 SmartSDLC Setup Script
echo ========================

REM Check Python version
echo Checking Python version...
python --version

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Create database
echo Initializing database...
python -c "from app import create_app; create_app()"

echo ✅ Setup complete!
echo.
echo To start the server, run:
echo   venv\Scripts\activate
echo   python run.py
pause
