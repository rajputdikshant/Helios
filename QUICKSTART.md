# Quick Start Guide

> **📖 For complete setup instructions, see [RUN_PROJECT.md](RUN_PROJECT.md)**

## 🚀 Get Running in 5 Minutes

### Step 1: Get Your API Keys

1. **Google Gemini API Key** (Required - FREE!):
   - Go to https://makersuite.google.com/app/apikey
   - Sign in with your Google account
   - Click "Create API Key" (instant approval)
   - Copy your API key

2. **NASA API Key** (Optional but recommended):
   - Go to https://api.nasa.gov/
   - Fill out the form (instant approval)
   - Copy your API key

### Step 2: Set Up Environment

Create a `.env` file in the project root:

```bash
GOOGLE_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-1.5-flash # Recommended: gemini-pro, gemini-1.5-pro, gemini-1.5-flash
NASA_API_KEY=your-nasa-key-here
```

### Step 3: Install and Run

**On Linux/Mac:**
```bash
chmod +x start.sh
./start.sh

# Or, manually activate venv and run uvicorn
```

**On Windows:**
```bash
start.bat

# Or, manually activate venv and run uvicorn
```

**Frontend (in a new terminal):**
```bash
cd frontend
npm install
npm run dev
```

### Step 4: Test It

1. Open http://localhost:3000 in your browser
2. Click on `POST /trigger-analysis` (through the UI)
3. Wait 1-2 minutes for AI agents (they are slow!)
4. Check http://localhost:3000 for the results

### Step 5: Use the API

**Trigger analysis (from project root):**
```bash
curl -X POST "http://localhost:8000/trigger-analysis"
```

**Check status:**
```bash
curl "http://localhost:8000/status"
```

**Or use the test script:**
```bash
python test_api.py
```

## 🐳 Docker Quick Start

```bash
# Build
docker build -t helios-watch .

# Run (with .env file)
docker run -p 8000:8000 --env-file .env helios-watch
```

## ☁️ Deploy to Railway

1. Push code to GitHub
2. Go to https://railway.app
3. New Project → Deploy from GitHub
4. Add environment variables:
   - `GOOGLE_API_KEY` (your Gemini API key)
   - `GEMINI_MODEL` (optional, defaults to gemini-pro, recommended: gemini-1.5-flash)
   - `NASA_API_KEY` (optional)
5. Deploy!

## ❓ Troubleshooting

**"GOOGLE_API_KEY not found"**
- Make sure your `.env` file exists and has the key
- Get your free key at https://makersuite.google.com/app/apikey

**"Analysis taking too long"**
- Normal! AI agents take 30-60 seconds. Be patient.

**"NASA API rate limit"**
- Get your own free NASA API key at https://api.nasa.gov/

**"Module not found"**
- Make sure you activated the virtual environment
- Run `pip install -r requirements.txt`

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check out the API docs at http://localhost:8000/docs
- Customize the agents in `main.py`
- Add a frontend dashboard!

