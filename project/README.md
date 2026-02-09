# ChainSense AI - Autonomous Supply Chain Decision System

![ChainSense AI](https://img.shields.io/badge/Gemini%203-Powered-4285F4?style=for-the-badge&logo=google)
![Action Era AI](https://img.shields.io/badge/Action%20Era-AI-7C3AED?style=for-the-badge)
![Multi-Objective](https://img.shields.io/badge/Multi--Objective-Optimization-10B981?style=for-the-badge)

## Problem Statement

Modern supply chains face frequent disruptions (weather, capacity loss, delays) and must balance **cost, service level, resilience, and sustainability** simultaneously. Existing systems optimize objectives in isolation and fail to adapt dynamically.

**ChainSense AI** builds an autonomous AI decision agent that:
- Monitors supply chain states
- Detects disruptions
- Evaluates multi-objective trade-offs
- Selects adaptive strategies
- Explains decisions transparently

## Why This is Action Era AI

ChainSense AI demonstrates autonomous decision-making with multi-step reasoning:

✅ **NOT a chatbot** - No prompt interface, no conversational AI
✅ **NOT basic RAG** - No document retrieval
✅ **Action-oriented** - Detects, analyzes, decides, and acts autonomously
✅ **Multi-step reasoning** - Complex decision loops with fallback logic
✅ **Multi-objective optimization** - Balances cost, service, resilience, sustainability
✅ **Transparent** - Explains every decision with confidence scores

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      ChainSense AI System                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐      │
│  │  Disruption  │───▶│  Simulation  │───▶│    Gemini 3  │      │
│  │    Engine    │    │    Layer     │    │Strategic     │      │
│  │              │    │              │    │  Reasoning   │      │
│  │ • Weather    │    │ • Cost       │    │              │      │
│  │ • Capacity   │    │ • Service    │    │ Analyzes     │      │
│  │ • Routes     │    │ • Resilience │    │ trade-offs   │      │
│  │ • Demand     │    │ • Sustainability│ │ & selects    │      │
│  │ • Supplier   │    │              │    │ strategy     │      │
│  └──────────────┘    └──────────────┘    └──────────────┘      │
│         │                    │                     │             │
│         └────────────────────┴─────────────────────┘             │
│                              │                                   │
│                              ▼                                   │
│                    ┌──────────────────┐                          │
│                    │  Orchestrator    │                          │
│                    │  Decision Loop   │                          │
│                    │                  │                          │
│                    │ 1. Baseline      │                          │
│                    │ 2. Inject        │                          │
│                    │ 3. Analyze       │                          │
│                    │ 4. Decide        │                          │
│                    │ 5. Apply         │                          │
│                    │ 6. Evaluate      │                          │
│                    └──────────────────┘                          │
│                              │                                   │
│                              ▼                                   │
│                    ┌──────────────────┐                          │
│                    │   React Dashboard│                          │
│                    │                  │                          │
│                    │ • Metrics Cards  │                          │
│                    │ • Disruption Panel│                         │
│                    │ • Decision Panel │                          │
│                    │ • Comparison Chart│                         │
│                    └──────────────────┘                          │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

## How Gemini 3 is Used

**Gemini 3 is NOT used as a calculator or chatbot. It acts as a strategic reasoning engine.**

### Inputs to Gemini:
- Summarized system state (routes, capacity, service level)
- Metric deltas (before vs after disruption)
- Available actions (REROUTE, REALLOCATE, BUFFER, HOLD)
- Objective priorities (service 40%, cost 30%, resilience 20%, sustainability 10%)

### Outputs from Gemini (Structured JSON):
```json
{
  "decision": "REROUTE",
  "confidence": 0.85,
  "rationale": "Service level dropped 15%. Activating backup routes maintains customer commitments with acceptable cost increase.",
  "risk_acknowledged": true
}
```

### Key Features:
- **Retry logic** for API failures
- **Rate-limit handling** with exponential backoff
- **Fallback decision** when Gemini is unavailable
- **JSON validation** to ensure structured outputs

## Mathematical Simulation Layer

All math is **deterministic and reproducible** (no LLM calculations):

### 1. Cost Module
- Transport cost (distance × cost_per_km)
- Storage cost (inventory × storage_rate)
- Unmet demand penalty (unmet_units × penalty_rate)

### 2. Service Module
- Service level = fulfilled_demand / total_demand × 100
- Capacity utilization across routes and warehouses

### 3. Resilience Module
- Redundancy score (active routes, connectivity)
- Capacity buffer (spare capacity / total capacity)
- Disruption impact severity

### 4. Sustainability Module
- CO2 emissions (distance × co2_per_km)
- Transport mode efficiency
- Carbon footprint score (0-100, higher is better)

## Technology Stack

### Backend (Python)
- **FastAPI** - High-performance REST API
- **Google Gemini 3** - Strategic reasoning engine
- **Mathematical simulation** - Deterministic metrics calculation

### Frontend (React + TypeScript)
- **React 18** - Modern UI framework
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **Lucide React** - Icon library

## Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Add your Gemini API key to .env
echo "GEMINI_API_KEY=your_key_here" >> .env

# Run backend server
python main.py
```

Backend will run on `http://localhost:8000`

### Frontend Setup

```bash
# Navigate to project root
cd ..

# Install Node dependencies
npm install

# Create .env file
cp .env.example .env

# Run frontend (in development)
npm run dev
```

Frontend will run on `http://localhost:5173`

## Usage

### One-Click Demo

1. Open the application in your browser
2. Click **"Configure"** and enter your Gemini API key
3. (Optional) Select a specific disruption type or leave as "Random"
4. Click **"Run Simulation"**

The system will:
1. Calculate baseline metrics
2. Inject a disruption
3. Call Gemini for strategic decision
4. Apply the decision
5. Show before/after comparison

### API Endpoints

```bash
# Health check
GET http://localhost:8000/api/health

# Run simulation
POST http://localhost:8000/api/simulation/run
{
  "disruption_type": "weather",
  "gemini_api_key": "your_key"
}

# Get baseline metrics
GET http://localhost:8000/api/simulation/baseline

# List disruption types
GET http://localhost:8000/api/disruption-types
```

## Demo Scenarios

### Scenario 1: Weather Disruption
- System detects severe weather event
- 40% capacity loss on multiple routes
- Gemini decides: REROUTE via alternative paths
- Result: Service level maintained, cost +12%

### Scenario 2: Capacity Loss
- Warehouse capacity reduced by 35%
- Service level drops 18%
- Gemini decides: REALLOCATE inventory
- Result: Service recovered to 96%, balanced distribution

### Scenario 3: Route Failure
- Critical route becomes unavailable
- High severity disruption detected
- Gemini decides: REROUTE + BUFFER
- Result: Resilience improved, redundancy increased

## Hackathon Alignment

### Google Gemini 3 Integration
✅ Uses Gemini 2.0 Flash (or Gemini 3 Pro when available)
✅ Structured JSON outputs with validation
✅ Strategic reasoning, not calculation
✅ Handles API failures gracefully

### Action Era AI
✅ Autonomous multi-step decision loops
✅ No chatbot interface
✅ Closed-loop action system
✅ Proactive disruption detection

### Multi-Objective Optimization
✅ Balances 4 objectives simultaneously
✅ Transparent trade-off analysis
✅ Explainable decisions

### Production-Ready Features
✅ Error handling and fallbacks
✅ Rate limiting and retry logic
✅ Type-safe implementation
✅ Modular, maintainable code

## Key Differentiators

| Feature | ChainSense AI | Traditional Systems |
|---------|---------------|---------------------|
| Decision Making | Autonomous, AI-driven | Manual or rule-based |
| Optimization | Multi-objective | Single objective |
| Disruption Response | Real-time adaptation | Predetermined playbooks |
| Explainability | Full transparency | Black box |
| Reasoning Engine | Gemini 3 strategic reasoning | Fixed algorithms |

## Future Enhancements

- Real-time data integration (IoT sensors, weather APIs)
- Historical disruption learning
- Multi-agent collaboration across supply chain tiers
- Predictive disruption forecasting
- Integration with ERP systems

## Project Structure

```
chainsense-ai/
├── backend/
│   ├── data/
│   │   └── scenario.json          # Supply chain scenario data
│   ├── disruption/
│   │   └── disruption_engine.py   # Disruption generator
│   ├── simulation/
│   │   ├── cost.py                # Cost calculations
│   │   ├── service.py             # Service level metrics
│   │   ├── resilience.py          # Resilience scoring
│   │   └── sustainability.py      # Carbon footprint
│   ├── gemini/
│   │   ├── agent.py               # Gemini integration
│   │   └── prompts.py             # Prompt templates
│   ├── orchestrator/
│   │   └── controller.py          # Decision loop orchestrator
│   ├── main.py                    # FastAPI server
│   └── requirements.txt
├── src/
│   ├── components/
│   │   ├── MetricCard.tsx         # Metric display
│   │   ├── DisruptionPanel.tsx    # Disruption info
│   │   ├── DecisionPanel.tsx      # AI decision display
│   │   └── ComparisonChart.tsx    # Before/after charts
│   ├── services/
│   │   └── api.ts                 # API client
│   ├── types/
│   │   └── index.ts               # TypeScript types
│   └── App.tsx                    # Main application
└── README.md
```

## License

MIT License - Built for Google Gemini 3 Hackathon

## Acknowledgments

- Google Gemini API for strategic reasoning capabilities
- FastAPI for high-performance backend framework
- React + TypeScript for modern frontend development

---

**ChainSense AI** - Where autonomous AI meets supply chain resilience.
