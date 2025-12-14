#!/bin/bash
# Startup script for Helios-Watch

echo "🚀 Starting Helios-Watch API Server..."
echo ""

# # Check if .env exists
# if [ ! -f .env ]; then
#     echo "⚠️  Warning: .env file not found!"
#     echo "   Please create .env file with your GOOGLE_API_KEY"
#     echo "   Example:"
#     echo "   GOOGLE_API_KEY=your_key_here"
#     echo "   GEMINI_MODEL=gemini-pro"
#     echo "   Get your free key at: https://makersuite.google.com/app/apikey"
#     echo ""
# fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Start server
echo "🌞 Starting FastAPI server..."
echo "   API will be available at: http://localhost:8000"
echo "   API docs at: http://localhost:8000/docs"
echo ""
uvicorn main:app --reload --host 0.0.0.0 --port 8000

