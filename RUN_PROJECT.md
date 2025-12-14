# How to Run Helios-Watch Project

Complete step-by-step guide to get the project running.

## 📋 Prerequisites

Before starting, make sure you have:

1. **Python 3.9+** (3.13+ recommended)
   ```bash
   python3 --version
   ```

2. **Node.js 18+** (for frontend)
   ```bash
   node --version
   npm --version
   ```

3. **API Keys**:
   - **Google Gemini API Key** (FREE): https://makersuite.google.com/app/apikey
   - **NASA API Key** (Optional, FREE): https://api.nasa.gov/

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Get Your API Keys

1. **Google Gemini API Key**:
   - Go to https://makersuite.google.com/app/apikey
   - Sign in with Google account
   - Click "Create API Key"
   - Copy the key

2. **NASA API Key** (Optional):
   - Go to https://api.nasa.gov/
   - Fill the form (instant approval)
   - Copy the key

### Step 2: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# In the neural_network directory
cat > .env << EOF
GOOGLE_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-pro
NASA_API_KEY=DEMO_KEY
EOF
```

Or manually create `.env` file:
```
GOOGLE_API_KEY=AIzaSy...your_key_here
GEMINI_MODEL=gemini-pro
NASA_API_KEY=DEMO_KEY
```

### Step 3: Run Backend

**Option A: Using the startup script (Recommended)**

```bash
# Linux/Mac
chmod +x start.sh
./start.sh

# Windows
start.bat
```

**Option B: Manual setup**

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

Backend will run on: **http://localhost:8000**

### Step 4: Run Frontend (in a new terminal)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

Frontend will run on: **http://localhost:3000**

### Step 5: Open in Browser

1. Open **http://localhost:3000** in your browser
2. You should see the beautiful Helios-Watch dashboard!
3. Click "Start Analysis" to trigger the AI agents

---

## 📝 Detailed Instructions

### Backend Setup (FastAPI)

1. **Navigate to project root**:
   ```bash
   cd ~/neural_network
   ```

2. **Create and activate virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # OR
   venv\Scripts\activate  # Windows
   ```

3. **Install Python dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Create `.env` file** (if not done already):
   ```bash
   echo "GOOGLE_API_KEY=your_key_here" > .env
   echo "GEMINI_MODEL=gemini-pro" >> .env
   echo "NASA_API_KEY=DEMO_KEY" >> .env
   ```

5. **Start the backend server**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   You should see:
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000
   INFO:     Application startup complete.
   ```

6. **Test the backend**:
   - Visit http://localhost:8000/docs for API documentation
   - Visit http://localhost:8000/health to check health

### Frontend Setup (React)

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies** (first time only):
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm run dev
   ```

   You should see:
   ```
   VITE v5.x.x  ready in xxx ms
   ➜  Local:   http://localhost:3000/
   ```

4. **Open in browser**:
   - The frontend will automatically open, or
   - Manually visit http://localhost:3000

---

## 🧪 Testing the Project

### Test Backend API

1. **Health Check**:
   ```bash
   curl http://localhost:8000/health
   ```

2. **Get Raw Data**:
   ```bash
   curl http://localhost:8000/raw-data?days=7
   ```

3. **Trigger Analysis**:
   ```bash
   curl -X POST http://localhost:8000/trigger-analysis
   ```

4. **Check Status**:
   ```bash
   curl http://localhost:8000/status
   ```

### Test Frontend

1. Open http://localhost:3000
2. Click "Start Analysis" button
3. Wait 30-60 seconds (AI agents need time)
4. The dashboard will automatically update with results

### Use the Test Script

```bash
# From project root
python test_api.py
```

---

## 🐳 Running with Docker

### Build and Run

```bash
# Build the Docker image
docker build -t helios-watch .

# Run the container
docker run -p 8000:8000 --env-file .env helios-watch
```

---

## 🔧 Troubleshooting

### Backend Issues

**"GOOGLE_API_KEY not found"**
```bash
# Make sure .env file exists and has the key
cat .env
# Should show: GOOGLE_API_KEY=your_key_here
```

**"Module not found"**
```bash
# Make sure virtual environment is activated
which python  # Should show venv path
# Reinstall dependencies
pip install -r requirements.txt
```

**"Port 8000 already in use"**
```bash
# Kill the process using port 8000
# Linux/Mac:
lsof -ti:8000 | xargs kill
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**"CrewAI import error"**
```bash
# Make sure you're using Python 3.9+
python3 --version
# Reinstall crewai
pip install --upgrade crewai
```

### Frontend Issues

**"npm: command not found"**
```bash
# Install Node.js from https://nodejs.org/
# Or use nvm:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 18
```

**"Port 3000 already in use"**
```bash
# Change port in vite.config.js or:
npm run dev -- --port 3001
```

**"Cannot connect to backend"**
```bash
# Make sure backend is running on port 8000
curl http://localhost:8000/health

# Check frontend/.env or vite.config.js proxy settings
```

**"Module not found" errors**
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### API Issues

**"Analysis taking too long"**
- This is normal! AI agents take 30-60 seconds
- Check the backend logs for progress
- Make sure GOOGLE_API_KEY is valid

**"NASA API rate limit"**
- DEMO_KEY has strict limits
- Get your own free key at https://api.nasa.gov/
- Update NASA_API_KEY in .env

**"No flare data"**
- Check if there were actual flares in the date range
- Try a longer date range (30 days)
- Check NASA API status

---

## 📊 Project Structure

```
neural_network/
├── main.py                 # FastAPI backend
├── nasa_donki.py          # NASA API service
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this!)
├── start.sh              # Backend startup script
├── start.bat             # Windows startup script
├── test_api.py          # API test script
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API service
│   │   └── App.jsx       # Main app
│   ├── package.json      # Node dependencies
│   └── vite.config.js    # Vite config
└── README.md             # Main documentation
```

---

## 🎯 Quick Commands Reference

### Backend
```bash
# Start backend
./start.sh              # Linux/Mac
start.bat               # Windows
uvicorn main:app --reload  # Manual

# Test backend
curl http://localhost:8000/health
python test_api.py
```

### Frontend
```bash
# Start frontend
cd frontend
npm install            # First time
npm run dev            # Development server
npm run build          # Production build
```

### Both Together
```bash
# Terminal 1: Backend
cd ~/neural_network
source venv/bin/activate
uvicorn main:app --reload

# Terminal 2: Frontend
cd ~/neural_network/frontend
npm run dev
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] `.env` file created with GOOGLE_API_KEY
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:3000
- [ ] Can access http://localhost:8000/docs
- [ ] Can access http://localhost:3000
- [ ] "Start Analysis" button works

---

## 🎉 You're Ready!

Once both servers are running:
1. Open http://localhost:3000
2. Click "Start Analysis"
3. Wait for AI agents to complete (30-60 seconds)
4. View the beautiful space weather analysis!

For more details, see:
- [README.md](README.md) - Full documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick reference
- [NASA_DONKI_GUIDE.md](NASA_DONKI_GUIDE.md) - API details

