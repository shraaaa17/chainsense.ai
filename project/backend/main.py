"""
FastAPI backend for ChainSense AI
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator.controller import SupplyChainOrchestrator

app = FastAPI(title="ChainSense AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = None


class RunSimulationRequest(BaseModel):
    disruption_type: Optional[str] = None
    gemini_api_key: Optional[str] = None


@app.on_event("startup")
async def startup_event():
    """Initialize orchestrator on startup"""
    global orchestrator
    scenario_path = os.path.join(os.path.dirname(__file__), 'data', 'scenario.json')

    gemini_key = os.getenv('GEMINI_API_KEY')

    try:
        orchestrator = SupplyChainOrchestrator(
            scenario_path=scenario_path,
            gemini_api_key=gemini_key
        )
        print("✅ Orchestrator initialized successfully")
    except Exception as e:
        print(f"⚠️  Warning: Orchestrator initialization failed: {e}")
        orchestrator = None


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "ChainSense AI",
        "version": "1.0.0"
    }


@app.get("/api/health")
async def health():
    """Detailed health check"""
    has_api_key = bool(os.getenv('GEMINI_API_KEY'))

    return {
        "status": "healthy",
        "orchestrator_initialized": orchestrator is not None,
        "gemini_api_configured": has_api_key
    }


@app.post("/api/simulation/run")
async def run_simulation(request: RunSimulationRequest):
    """Run complete simulation cycle"""
    global orchestrator

    if request.gemini_api_key:
        scenario_path = os.path.join(os.path.dirname(__file__), 'data', 'scenario.json')
        orchestrator = SupplyChainOrchestrator(
            scenario_path=scenario_path,
            gemini_api_key=request.gemini_api_key
        )

    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestrator not initialized. Please provide Gemini API key.")

    try:
        result = orchestrator.run_full_cycle(disruption_type=request.disruption_type)

        return {
            "success": True,
            "data": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Simulation failed: {str(e)}")


@app.get("/api/simulation/baseline")
async def get_baseline():
    """Calculate baseline metrics"""
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestrator not initialized")

    try:
        baseline = orchestrator.calculate_baseline()

        return {
            "success": True,
            "data": baseline
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Baseline calculation failed: {str(e)}")


@app.get("/api/disruption-types")
async def get_disruption_types():
    """Get available disruption types"""
    from disruption.disruption_engine import DisruptionEngine

    return {
        "success": True,
        "disruption_types": list(DisruptionEngine.DISRUPTION_TYPES.keys()),
        "details": DisruptionEngine.DISRUPTION_TYPES
    }


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 8000))

    print(f"🚀 Starting ChainSense AI Backend on port {port}")
    print(f"📚 API Docs: http://localhost:{port}/docs")

    uvicorn.run(app, host="0.0.0.0", port=port)
