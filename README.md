# Helios-Watch: Agentic Space Weather Analyst

A sophisticated AI-powered system that monitors solar flares in real-time using NASA's DONKI API and analyzes them using Power Law distribution statistics. The system uses CrewAI agents to autonomously detect anomalies and generate space weather alerts.

## 🌟 Features

- **Comprehensive Space Weather Monitoring**: Fetches live data from NASA DONKI API
  - Solar Flares (FLR)
  - Coronal Mass Ejections (CME)
  - Geomagnetic Storms (GST)
  - Solar Energetic Particles (SEP)
  - Space Weather Notifications
- **Power Law Analysis**: Detects statistical anomalies in flare distributions
- **Agentic AI**: Three specialized AI agents work together:
  - **Sentinel**: Fetches and summarizes solar flare data
  - **Physicist**: Analyzes Power Law distributions for anomalies
  - **Broadcaster**: Generates human-readable alerts
- **Asynchronous Processing**: Background tasks handle slow AI agent operations
- **RESTful API**: FastAPI endpoints for triggering analysis and checking status
- **Robust API Integration**: Enhanced error handling, date validation, and multiple data type support

## 🔬 Scientific Background

Solar flares follow a Power Law distribution, similar to earthquakes. The frequency of flares is inversely proportional to their energy. When the Power Law slope (alpha) flattens below 1.5, it indicates more high-energy flares than statistically expected, signaling potential space weather risks.

**Real-world Impact**: Solar flares can disrupt:
- GPS navigation systems
- Radio communications
- Power grids on Earth

## 🚀 Quick Start

> **📖 For detailed step-by-step instructions, see [RUN_PROJECT.md](RUN_PROJECT.md)**

### Prerequisites

- Python 3.9+ (3.13+ recommended)
- Node.js 18+ (for frontend)
- Google Gemini API key (for CrewAI agents) - Get free at https://makersuite.google.com/app/apikey
- NASA API key (optional, DEMO_KEY works but has rate limits)

### Full Stack Setup

#### Backend (FastAPI)

1. **Navigate to project root**:
   ```bash
   cd neural_network
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   # Create .env file
   echo "GOOGLE_API_KEY=your_gemini_key_here" > .env
   echo "GEMINI_MODEL=gemini-pro" >> .env
   echo "NASA_API_KEY=DEMO_KEY" >> .env
   ```
   
   **Get your Gemini API key**: Visit https://makersuite.google.com/app/apikey (free!)

5. **Run the backend server**:
   ```bash
   uvicorn main:app --reload
   ```
   Backend runs on `http://localhost:8000`

#### Frontend (React)

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the frontend**:
   ```bash
   npm run dev
   ```
   Frontend runs on `http://localhost:3000`

4. **Open in browser**:
   Visit `http://localhost:3000` to see the beautiful dashboard!

### Quick Start Scripts

**Backend:**
```bash
./start.sh  # Linux/Mac
start.bat   # Windows
```

**Frontend:**
```bash
cd frontend && npm install && npm run dev
```

## 🎨 Frontend Features

The React frontend provides a stunning, space-themed interface:

- **Real-time Dashboard**: Live monitoring of solar flare analysis
- **Interactive Charts**: Power law distribution visualizations
- **Status Polling**: Automatic updates when analysis completes
- **Beautiful UI**: Space-themed design with animations
- **Responsive Design**: Works on desktop, tablet, and mobile

### Frontend Tech Stack

- React 18 with Vite
- Tailwind CSS for styling
- Framer Motion for animations
- Recharts for data visualization
- Axios for API calls

## 📡 API Endpoints

### `GET /`
Root endpoint with API information.

### `POST /trigger-analysis`
Triggers a new solar flare analysis. Returns immediately while agents work in background.

**Query Parameters**:
- `date_range` (optional): `"last_7_days"` or `"last_30_days"` (default: `"last_7_days"`)

**Response**:
```json
{
  "status": "Analysis started",
  "message": "Solar flare analysis initiated...",
  "timestamp": "2024-01-01T12:00:00"
}
```

### `GET /status`
Returns the latest analysis report or processing status.

**Response** (when complete):
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "date_range": "2023-12-25 to 2024-01-01",
  "data_summary": {
    "total_flares": 15,
    "power_law_alpha": 1.45,
    "anomaly_detected": true
  },
  "agent_report": "...",
  "status": "completed"
}
```

### `GET /raw-data`
Get raw space weather data from NASA DONKI API (bypasses agents).

**Query Parameters**:
- `days` (optional): Number of days to fetch (1-30, default: 7)
- `data_type` (optional): Type of data - `FLR` (Solar Flares), `CME` (Coronal Mass Ejections), `GST` (Geomagnetic Storms), `SEP` (Solar Energetic Particles), `notifications` (default: `FLR`)

**Example**:
```bash
GET /raw-data?days=7&data_type=CME
```

### `GET /space-weather-summary`
Get a comprehensive summary of all space weather events.

**Query Parameters**:
- `days` (optional): Number of days to fetch (1-30, default: 7)

**Response**:
```json
{
  "date_range": "2024-01-01 to 2024-01-08",
  "summary": {
    "solar_flares": { "count": 15, "description": "..." },
    "coronal_mass_ejections": { "count": 3, "description": "..." },
    "geomagnetic_storms": { "count": 2, "description": "..." },
    "solar_energetic_particles": { "count": 1, "description": "..." },
    "notifications": { "count": 20, "description": "..." }
  },
  "total_events": 21
}
```

### `GET /health`
Health check endpoint with NASA API connectivity test.

## 🐳 Docker Deployment

### Build and run locally:
```bash
docker build -t helios-watch .
docker run -p 8000:8000 --env-file .env helios-watch
```

## ☁️ Deployment to Railway/Render

### Railway.app

1. **Create a new project** on Railway
2. **Connect your GitHub repository**
3. **Add environment variables**:
   - `GOOGLE_API_KEY`: Your Google Gemini API key (get free at https://makersuite.google.com/app/apikey)
   - `GEMINI_MODEL`: (optional) Model name (default: gemini-pro)
   - `NASA_API_KEY`: (optional) Your NASA API key
4. **Deploy**: Railway will automatically detect the Dockerfile and deploy

### Render.com

1. **Create a new Web Service**
2. **Connect your repository**
3. **Build settings**:
   - Build Command: `docker build -t helios-watch .`
   - Start Command: (handled by Dockerfile)
4. **Environment variables**: 
   - `GOOGLE_API_KEY`: Your Gemini API key
   - `GEMINI_MODEL`: (optional) Model name
   - `NASA_API_KEY`: (optional)
5. **Deploy**

## 🔧 Configuration

### Environment Variables

- `GOOGLE_API_KEY` (required): Your Google Gemini API key for CrewAI agents
- `GEMINI_MODEL` (optional): Model to use (default: `gemini-pro`)
- `NASA_API_KEY` (optional): NASA API key (default: `DEMO_KEY` with rate limits)
- `PORT` (optional): Server port (default: `8000`)

### Getting API Keys

- **Google Gemini**: https://makersuite.google.com/app/apikey (free, instant approval!)
- **NASA**: https://api.nasa.gov/ (free, instant approval)

## 📊 How It Works

1. **Trigger Analysis**: Client calls `/trigger-analysis`
2. **Background Task**: FastAPI spawns a background task (non-blocking)
3. **Data Fetching**: Enhanced NASA DONKI service fetches solar flare data with proper error handling
4. **Power Law Analysis**: Physicist agent calculates Power Law slope (alpha) from flare energies
5. **Anomaly Detection**: If alpha < 1.5, anomaly is flagged (more high-energy flares than expected)
6. **Alert Generation**: Broadcaster agent creates human-readable report with risk assessment
7. **Status Check**: Client polls `/status` to retrieve results

### NASA DONKI API Integration

The project uses a dedicated `DONKIService` class that:
- Validates date ranges (max 30 days per API limits)
- Handles errors gracefully with retries
- Supports multiple space weather event types
- Provides type-safe access to all DONKI endpoints
- Includes proper logging and error messages

## 🧪 Testing

### Using curl:

```bash
# Trigger analysis
curl -X POST "http://localhost:8000/trigger-analysis?date_range=last_7_days"

# Check status (wait 1-2 minutes)
curl "http://localhost:8000/status"

# Get raw data
curl "http://localhost:8000/raw-data?days=7"
```

### Using Python:

```python
import requests
import time

# Trigger analysis
response = requests.post("http://localhost:8000/trigger-analysis")
print(response.json())

# Wait and check status
time.sleep(60)
status = requests.get("http://localhost:8000/status")
print(status.json())
```

## 🎯 Why This Project is Impressive

1. **Real Data**: Uses live NASA API, not static datasets
2. **Agentic AI**: Agents perform scientific analysis, not just summarization
3. **Asynchronous Architecture**: Solves the "LLM timeout" problem with background tasks
4. **Scientific Rigor**: Implements actual Power Law statistics
5. **Production-Ready**: Dockerized, deployable, with proper error handling

## 📝 Notes

- Analysis typically takes 30-60 seconds (AI agents are slow)
- NASA DEMO_KEY has rate limits (get your own key for production)
- Google Gemini API is free with generous rate limits
- Reports are saved to `latest_report.json` (included in .gitignore)

## 🤝 Contributing

This is a demonstration project. Feel free to extend it with:
- Frontend dashboard
- Database persistence
- WebSocket real-time updates
- Email/SMS alerts
- Historical trend analysis

## 📄 License

MIT License - feel free to use this for your projects!

## 🙏 Acknowledgments

- NASA DONKI API for solar flare data
- CrewAI for the agent framework
- FastAPI for the async web framework

