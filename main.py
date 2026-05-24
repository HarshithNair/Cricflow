import os
import random
from fastapi import FastAPI, Response, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional

from core.mock_data import SCENARIOS
from core.engine import CricFlowEngine

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CricFlow API Backend", version="2.4")

# Configure CORS to allow static frontends (e.g. GitHub Pages or file://) to access the backend APIs
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global live scoreboard simulation state
class LiveScoreState:
    def __init__(self):
        self.team = "RCB"
        self.runs = 182
        self.wickets = 4
        self.overs = 17
        self.balls = 4
        self.bowler = "Mohammed Siraj"
        self.batsman = "Virat Kohli"
        self.non_striker = "Dinesh Karthik"
        
    def tick(self):
        # Progress the game by one delivery
        self.balls += 1
        if self.balls >= 6:
            self.overs += 1
            self.balls = 0
            
        # Random run scoring: 0, 1, 2, 4, 6 (weighted)
        runs_pool = [0, 0, 1, 1, 2, 4, 6]
        scored = random.choice(runs_pool)
        self.runs += scored
        
        # Simulated wickets capped to keep the match alive
        if self.wickets < 9 and random.random() < 0.05:
            self.wickets += 1
            
        # Random bowler rotation occasionally
        if self.balls == 0:
            bowlers = ["Mohammed Siraj", "Yuzvendra Chahal", "Glenn Maxwell", "Harshal Patel"]
            self.bowler = random.choice([b for b in bowlers if b != self.bowler])

    def get_score_string(self):
        return f"{self.team} {self.runs}/{self.wickets} ({self.overs}.{self.balls})"

live_score = LiveScoreState()

class AnalyzeRequest(BaseModel):
    scenario_id: Optional[str] = None
    video_url: Optional[str] = None
    file_name: Optional[str] = None

@app.get("/api/live-score")
def get_live_score():
    # Progress score slightly on each poll to make the dashboard feel active and live!
    live_score.tick()
    return {
        "team": live_score.team,
        "runs": live_score.runs,
        "wickets": live_score.wickets,
        "overs": f"{live_score.overs}.{live_score.balls}",
        "score_str": live_score.get_score_string(),
        "bowler": live_score.bowler,
        "batsman": live_score.batsman,
        "non_striker": live_score.non_striker,
        "status": "LIVE IPL STREAM ACTIVE"
    }

@app.post("/api/analyze")
def analyze_delivery(request: AnalyzeRequest):
    scenario_id = request.scenario_id
    
    # Auto-resolve scenario if none provided (e.g. youtube url or custom upload)
    if not scenario_id or scenario_id not in SCENARIOS:
        if request.video_url and "caught" in request.video_url.lower():
            scenario_id = "caught_behind"
        elif request.file_name and "lbw" in request.file_name.lower():
            scenario_id = "lbw"
        else:
            # Fallback to random choice
            scenario_id = random.choice(list(SCENARIOS.keys()))
            
    scenario = SCENARIOS[scenario_id].copy()
    
    # Hydrate with dynamically generated SVG visual assets
    audio_type = scenario.get("audio_data_type", "flatline")
    capture_type = scenario.get("capture_type", "clear_gap")
    
    scenario["svg_stadium"] = CricFlowEngine.get_welcome_stadium()
    scenario["svg_waveform"] = CricFlowEngine.get_acoustic_wave(audio_type)
    scenario["svg_trajectory"] = CricFlowEngine.get_geometric_path(capture_type)
    scenario["svg_moment_frame"] = CricFlowEngine.get_moment_of_truth_frame(capture_type)
    
    return scenario

@app.post("/api/generate-report")
def generate_report(scenario_data: dict):
    try:
        pdf_bytes = CricFlowEngine.generate_pdf_report(scenario_data)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=CricFlow_Report_{scenario_data.get('id', 'Match')}.pdf",
                "Access-Control-Expose-Headers": "Content-Disposition"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF Generation failed: {str(e)}")

# Ensure public folder structure exists before mounting
os.makedirs("public/js", exist_ok=True)

# Mount frontend assets
app.mount("/public", StaticFiles(directory="public"), name="public")

# Render index.html at root url
@app.get("/")
def read_root():
    index_path = os.path.join("public", "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"status": "Backend running, index.html is missing in public/"}

# Render payment.html for checkout redirections
@app.get("/payment")
def read_payment():
    payment_path = os.path.join("public", "payment.html")
    if os.path.exists(payment_path):
        return FileResponse(payment_path)
    return {"status": "Payment page is missing in public/"}

# Mount static files at root for root-relative paths when running locally
app.mount("/", StaticFiles(directory="public"), name="root_static")

if __name__ == "__main__":
    import uvicorn
    # Start on port 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

