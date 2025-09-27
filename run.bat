@echo off
echo 🚀 CollegeBuddy Quick Start
echo ============================

:: Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    py -3.12 -m venv .venv
)

:: Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

:: Install dependencies
echo Installing dependencies...
pip install -e .

:: Check if .env file exists
if not exist ".env" (
    echo.
    echo ⚠️  WARNING: .env file not found!
    echo Please create a .env file with your Groq API key:
    echo.
    echo GROQ_API_KEY=your_groq_api_key_here
    echo GROQ_MODEL=llama-3.1-8b-instant
    echo.
    echo You can copy .env.example to .env and update it.
    pause
)

echo.
echo ✅ Setup complete!
echo 📚 Sample college documents are in data/docs/
echo 🌐 Starting server at http://localhost:8000
echo.

:: Start the server
python server.py