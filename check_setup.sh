#!/bin/bash
# Setup verification script for Helios-Watch

echo "🔍 Checking Helios-Watch Setup..."
echo ""

# Check Python
echo "📦 Checking Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✓ Python found: $PYTHON_VERSION"
else
    echo "❌ Python 3 not found!"
    exit 1
fi

# Check Node.js
echo "📦 Checking Node.js..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "✓ Node.js found: $NODE_VERSION"
else
    echo "⚠️  Node.js not found (needed for frontend)"
fi

# Check .env file
echo ""
echo "🔐 Checking .env file..."
if [ -f .env ]; then
    echo "✓ .env file exists"
    
    # Check for GOOGLE_API_KEY
    if grep -q "GOOGLE_API_KEY" .env; then
        API_KEY=$(grep "GOOGLE_API_KEY" .env | cut -d'=' -f2 | tr -d ' "'"'"' | head -c 20)
        if [ -n "$API_KEY" ] && [ "$API_KEY" != "your_key_here" ]; then
            echo "✓ GOOGLE_API_KEY is set (starts with: ${API_KEY}...)"
        else
            echo "❌ GOOGLE_API_KEY is not set or is placeholder"
            echo "   Please set your actual API key in .env"
        fi
    else
        echo "❌ GOOGLE_API_KEY not found in .env"
    fi
    
    # Check for GEMINI_MODEL
    if grep -q "GEMINI_MODEL" .env; then
        MODEL=$(grep "GEMINI_MODEL" .env | cut -d'=' -f2 | tr -d ' ')
        echo "✓ GEMINI_MODEL is set: $MODEL"
    else
        echo "⚠️  GEMINI_MODEL not set (will use default: gemini-pro)"
    fi
else
    echo "❌ .env file not found!"
    echo "   Create it with:"
    echo "   echo 'GOOGLE_API_KEY=your_key_here' > .env"
    echo "   echo 'GEMINI_MODEL=gemini-pro' >> .env"
    exit 1
fi

# Check virtual environment
echo ""
echo "🐍 Checking Python virtual environment..."
if [ -d "venv" ]; then
    echo "✓ Virtual environment exists"
    if [ -f "venv/bin/activate" ] || [ -f "venv/Scripts/activate" ]; then
        echo "✓ Virtual environment is valid"
    fi
else
    echo "⚠️  Virtual environment not found"
    echo "   Create it with: python3 -m venv venv"
fi

# Check if packages are installed
echo ""
echo "📚 Checking Python packages..."
if [ -d "venv" ]; then
    source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null
    
    if python3 -c "import crewai" 2>/dev/null; then
        echo "✓ crewai installed"
    else
        echo "❌ crewai not installed"
        echo "   Install with: pip install -r requirements.txt"
    fi
    
    if python3 -c "import langchain_google_genai" 2>/dev/null; then
        echo "✓ langchain-google-genai installed"
    else
        echo "❌ langchain-google-genai not installed"
    fi
    
    if python3 -c "import fastapi" 2>/dev/null; then
        echo "✓ fastapi installed"
    else
        echo "❌ fastapi not installed"
    fi
fi

# Test Gemini API
echo ""
echo "🧪 Testing Gemini API connection..."
if [ -f "test_gemini.py" ]; then
    if [ -d "venv" ]; then
        source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null
    fi
    python3 test_gemini.py 2>&1 | tail -5
else
    echo "⚠️  test_gemini.py not found"
fi

echo ""
echo "✅ Setup check complete!"
echo ""
echo "Next steps:"
echo "1. If API key test failed, fix your GOOGLE_API_KEY in .env"
echo "2. Start backend: ./start.sh (or uvicorn main:app --reload)"
echo "3. Start frontend: cd frontend && npm run dev"

