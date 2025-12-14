import os
import json
import logging
import time
try:
    import numpy as np
except Exception:
    np = None
import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional
try:
    from scipy import stats
except Exception:
    stats = None
from dotenv import load_dotenv

# FastAPI
from fastapi import FastAPI, BackgroundTasks, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

# CrewAI & LLM
try:
    from crewai import Agent, Task, Crew, LLM
except Exception:
    # Minimal, safe fallbacks so the app can run without the crewai package.
    class Agent:
        def __init__(self, role, goal, backstory, llm=None, verbose=False):
            self.role = role
            self.goal = goal
            self.backstory = backstory
            self.llm = llm
            self.verbose = verbose

        def act(self, prompt: str):
            return f"[{self.role}] simulated response to: {prompt[:120]}"

    class Task:
        def __init__(self, description, agent=None, expected_output=None):
            self.description = description
            self.agent = agent
            self.expected_output = expected_output

    class Crew:
        def __init__(self, agents=None, tasks=None, verbose=False):
            self.agents = agents or []
            self.tasks = tasks or []
            self.verbose = verbose

        def kickoff(self):
            # Return a simple object with a 'raw' attribute to mimic real Crew output
            class Res:
                def __init__(self, raw):
                    self.raw = raw

            outputs = []
            for t in self.tasks:
                agent = t.agent
                if agent and hasattr(agent, 'act'):
                    outputs.append(agent.act(t.description))
                else:
                    outputs.append(f"Task: {t.description} (no agent)")

            return Res(raw="\n\n".join(outputs))

    class LLM:
        def __init__(self, model=None, api_key=None, temperature=0.7):
            self.model = model
            self.api_key = api_key
            self.temperature = temperature

        def invoke(self, prompt: str):
            # Mimic a simple response object used in test scripts
            class R:
                def __init__(self, content):
                    self.content = content

            return R(content=f"Simulated LLM ({self.model}): {prompt[:200]}")

# Google Generative AI
import google.generativeai as genai

# NASA Tooling
try:
    from nasa_donki import DONKIService, extract_flare_energies
except ImportError:
    class DONKIService:
        def __init__(self, api_key): pass
        def get_solar_flares(self, start, end): return []
    def extract_flare_energies(data): return []
    print("WARNING: nasa_donki module not found. Using dummy data.")

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- CONFIGURATION ---
app = FastAPI(
    title="Helios-Watch API",
    description="Agentic Space Weather Analyst",
    version="1.0.5"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize NASA Service
NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")
donki_service = DONKIService(api_key=NASA_API_KEY)


# --- LLM FACTORY (THE FIX) ---
def get_llm():
    """
    Configures the LLM using the STANDARD 2.5 Flash model.
    CRITICAL FIX: 'gemini-2.5-flash-live' is WebSocket-only. 
    We must use 'gemini-2.5-flash' for standard agents.
    """
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

    if not api_key:
        error_msg = "GOOGLE_API_KEY is missing in .env file."
        logger.error(error_msg)
        raise ValueError(error_msg)

    # Clean the API key
    api_key = api_key.strip().strip('"').strip("'")
    
    # Set env vars for LiteLLM/CrewAI
    os.environ["GOOGLE_API_KEY"] = api_key
    os.environ["GEMINI_API_KEY"] = api_key

    # --- 1. TARGET MODEL: STANDARD 2.5 FLASH ---
    # The 'Live' model cannot be used here (it requires WebSockets).
    # We use the standard endpoint which is identical in intelligence.
    target_model = "gemini/gemini-2.5-flash"
    
    logger.info(f"Attempting to initialize model: {target_model}")

    try:
        # Initialize directly
        llm = LLM(
            model=target_model,
            api_key=api_key,
            temperature=0.7
        )
        return llm

    except Exception as e:
        logger.warning(f"Primary model {target_model} failed: {e}")
        logger.warning("Falling back to reliable 'gemini-1.5-flash'.")
        
        # --- 2. FALLBACK ---
        # If your API key doesn't have access to 2.5 yet, this ensures
        # the app doesn't crash.
        return LLM(
            model="gemini/gemini-1.5-flash",
            api_key=api_key,
            temperature=0.7
        )


# --- HELPER FUNCTIONS ---
def fetch_nasa_flare_data(start_date: str, end_date: str) -> List[Dict]:
    """Wrapper to fetch flare data safely."""
    try:
        return donki_service.get_solar_flares(start_date, end_date)
    except Exception as e:
        logger.error(f"Error fetching NASA data: {e}")
        return []

def calculate_power_law_alpha(flare_energies: List[float]) -> Dict:
    """Calculates the Power Law Alpha for solar flare distribution."""
    if len(flare_energies) < 3:
        return {"alpha": None, "error": "Insufficient data", "anomaly_detected": False}
    # Filter positive energies
    positive_energies = [e for e in flare_energies if isinstance(e, (int, float)) and e > 0]

    if len(positive_energies) < 3:
        return {"alpha": None, "error": "No valid energy", "anomaly_detected": False}

    # Sort descending
    energies_sorted = sorted(positive_energies, reverse=True)
    n = len(energies_sorted)
    ranks = list(range(1, n + 1))

    # Compute logs
    logE = [math.log10(e) for e in energies_sorted]
    logR = [math.log10(r) for r in ranks]

    # If scipy.stats is available, prefer it for regression
    try:
        if stats is not None:
            # stats.linregress expects arrays or lists
            slope, intercept, r_value, p_value, std_err = stats.linregress(logE, logR)
            alpha = -slope
            r_sq = r_value ** 2
        else:
            # Simple least-squares linear regression fallback
            mean_x = sum(logE) / n
            mean_y = sum(logR) / n
            num = sum((x - mean_x) * (y - mean_y) for x, y in zip(logE, logR))
            den = sum((x - mean_x) ** 2 for x in logE) or 1e-12
            slope = num / den
            alpha = -slope
            # compute r_squared
            ss_tot = sum((y - mean_y) ** 2 for y in logR)
            ss_res = sum((y - (slope * x + (mean_y - slope * mean_x))) ** 2 for x, y in zip(logE, logR))
            r_sq = 1 - ss_res / ss_tot if ss_tot > 0 else 0.0

        anomaly_detected = alpha < 1.5

        return {
            "alpha": round(alpha, 3),
            "r_squared": round(r_sq, 3),
            "anomaly_detected": anomaly_detected
        }
    except Exception as e:
        return {"alpha": None, "error": f"Regression failed: {str(e)}", "anomaly_detected": False}


# --- CREWAI LOGIC ---
def run_solar_analysis_crew(date_range: str = "last_7_days"):
    try:
        logger.info(f"Starting solar analysis crew for {date_range}")
        
        # 1. Prepare Data
        end_date = datetime.now()
        days = 30 if date_range == "last_30_days" else 7
        start_date = end_date - timedelta(days=days)
        
        start_str = start_date.strftime("%Y-%m-%d")
        end_str = end_date.strftime("%Y-%m-%d")
        
        flare_data = fetch_nasa_flare_data(start_str, end_str)
        flare_energies = extract_flare_energies(flare_data)
        
        flare_count = len(flare_data)
        power_law = calculate_power_law_alpha(flare_energies)
        
        sorted_flares = sorted(
            flare_data, 
            key=lambda x: x.get("peakTimeFlux", {}).get("flux", 0) if isinstance(x.get("peakTimeFlux"), dict) else 0, 
            reverse=True
        )[:3]

        summary_context = {
            "start_date": start_str,
            "end_date": end_str,
            "total_flares": flare_count,
            "power_law_alpha": power_law.get("alpha"),
            "anomaly_detected": power_law.get("anomaly_detected"),
            "top_flares": sorted_flares
        }

        # 2. Initialize LLM
        llm = get_llm()

        # 3. Define Agents
        sentinel = Agent(
            role='Solar Data Scout',
            goal='Summarize solar flare activity clearly',
            backstory='You are an expert space weather monitor.',
            llm=llm,
            verbose=True
        )
        
        physicist = Agent(
            role='Solar Astrophysicist',
            goal='Analyze statistical anomalies',
            backstory='You are an expert in solar physics.',
            llm=llm,
            verbose=True
        )
        
        broadcaster = Agent(
            role='Space Weather Broadcaster',
            goal='Generate public alerts',
            backstory='You communicate space weather risks.',
            llm=llm,
            verbose=True
        )

        # 4. Define Tasks
        task1 = Task(
            description=f"Analyze summary: {json.dumps(summary_context)}. Brief status report.",
            agent=sentinel,
            expected_output="A 2-paragraph summary."
        )
        
        task2 = Task(
            description=f"Evaluate Alpha ({power_law.get('alpha')}). Is it < 1.5? Risk assessment.",
            agent=physicist,
            expected_output="Technical risk assessment."
        )
        
        task3 = Task(
            description="Create JSON alert: {'level', 'headline', 'message'}.",
            agent=broadcaster,
            expected_output="Valid JSON string."
        )

        # 5. Run Crew
        crew = Crew(
            agents=[sentinel, physicist, broadcaster],
            tasks=[task1, task2, task3],
            verbose=True
        )
        
        result = crew.kickoff()
        
        final_output = str(result.raw) if hasattr(result, 'raw') else str(result)
        
        report = {
            "status": "completed",
            "timestamp": datetime.now().isoformat(),
            "report": final_output
        }
        
        with open("latest_report.json", "w") as f:
            json.dump(report, f, indent=2)
            
        return report

    except Exception as e:
        logger.error(f"Crew execution failed: {e}")
        err_report = {"status": "error", "error": str(e)}
        with open("latest_report.json", "w") as f:
            json.dump(err_report, f)
        return err_report


# --- API ENDPOINTS ---

@app.get("/")
def root():
    return {"status": "running", "service": "Helios-Watch"}

@app.get("/status")
def status():
    if os.path.exists("latest_report.json"):
        try:
            with open("latest_report.json") as f:
                return json.load(f)
        except Exception:
            return {"status": "error", "message": "Could not read report file."}
    return {"status": "pending", "message": "No analysis run yet."}

@app.post("/trigger-analysis")
def trigger_analysis(background_tasks: BackgroundTasks):
    background_tasks.add_task(run_solar_analysis_crew)
    return {"status": "started", "message": "Solar analysis crew dispatched."}

@app.get("/raw-data")
async def get_raw_data(
    days: int = Query(7, ge=1, le=30), 
    data_type: str = Query("FLR", regex="^(FLR|CME|GST)$")
):
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        start_str = start_date.strftime("%Y-%m-%d")
        end_str = end_date.strftime("%Y-%m-%d")

        if data_type == "FLR":
            data = fetch_nasa_flare_data(start_str, end_str)
            return {"status": "success", "count": len(data), "data": data}
        
        return {"status": "warning", "message": "Only FLR (Flares) supported currently."}

    except Exception as e:
        logger.error(f"Raw data error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)