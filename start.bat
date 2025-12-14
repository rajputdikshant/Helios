@echo off
REM Startup script for Helios-Watch (Windows)

echo Starting Helios-Watch API Server...
echo.

REM Check if .env exists
if not exist .env (
    echo Warning: .env file not found!
    echo Please create .env file with your GOOGLE_API_KEY
    echo Example:
    echo GOOGLE_API_KEY=your_key_here
    echo GEMINI_MODEL=gemini-pro
    echo Get your free key at: https://makersuite.google.com/app/apikey
    echo.
)

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Start server
echo Starting FastAPI server...
echo API will be available at: http://localhost:8000
echo API docs at: http://localhost:8000/docs
echo.
uvicorn main:app --reload --host 0.0.0.0 --port 8000

