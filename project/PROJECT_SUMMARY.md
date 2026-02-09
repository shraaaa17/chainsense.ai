# ChainSense AI - Project Summary

## What is ChainSense AI?

An **autonomous AI decision agent** that uses Gemini 3 to optimize supply chain operations by detecting disruptions, analyzing multi-objective trade-offs, and automatically selecting optimal recovery strategies.

## Key Features

🤖 **Autonomous Decision-Making**
- Detects disruptions automatically
- Analyzes 4 competing objectives (cost, service, resilience, sustainability)
- Selects and applies recovery strategies without human intervention

🧠 **Gemini 3 Strategic Reasoning**
- Uses Gemini as strategic reasoning engine (NOT calculator or chatbot)
- Structured JSON outputs with validation
- Retry logic and fallback decisions
- Confidence scoring for transparency

📊 **Multi-Objective Optimization**
- Balances cost, service level, resilience, and sustainability
- Transparent trade-off analysis
- Before/after metric comparison
- Recovery percentage tracking

🎯 **Production-Ready**
- Clean, modular architecture
- Comprehensive error handling
- Type-safe TypeScript + Python
- One-click demo capability

## Technology Stack

**Backend:** Python + FastAPI + Gemini 3
**Frontend:** React + TypeScript + Tailwind CSS
**Architecture:** Modular, event-driven, production-ready

## Quick Start

```bash
# 1. Backend
cd backend
pip install -r requirements.txt
export GEMINI_API_KEY=your_key
python main.py

# 2. Frontend (new terminal)
npm install
npm run dev

# 3. Open http://localhost:5173
```

## Project Structure

```
chainsense-ai/
├── backend/
│   ├── data/scenario.json              # Supply chain data
│   ├── disruption/disruption_engine.py # Event generator
│   ├── simulation/                     # Metric calculators
│   │   ├── cost.py
│   │   ├── service.py
│   │   ├── resilience.py
│   │   └── sustainability.py
│   ├── gemini/                         # AI agent
│   │   ├── agent.py
│   │   └── prompts.py
│   ├── orchestrator/controller.py      # Main decision loop
│   └── main.py                         # FastAPI server
├── src/
│   ├── components/                     # React components
│   ├── services/api.ts                 # API client
│   ├── types/index.ts                  # TypeScript types
│   └── App.tsx                         # Main app
├── README.md                           # Full documentation
├── QUICKSTART.md                       # Getting started guide
├── ARCHITECTURE.md                     # Technical architecture
├── HACKATHON_SUBMISSION.md            # Hackathon overview
└── PROJECT_SUMMARY.md                 # This file
```

## How It Works

1. **Baseline Calculation** - Measures normal supply chain performance
2. **Disruption Injection** - Simulates real-world events (weather, capacity loss, etc.)
3. **Impact Analysis** - Calculates metric changes across all objectives
4. **Gemini Reasoning** - AI analyzes trade-offs and selects optimal strategy
5. **Decision Application** - System automatically executes chosen action
6. **Outcome Evaluation** - Compares before/after results

## Example Output

```
Disruption: Severe Weather Event (52% impact)

Gemini Decision: REROUTE
Confidence: 87%
Rationale: Service level at risk. Activating backup routes
           maintains customer commitments with acceptable
           cost increase.

Results:
✓ Service Level: 100% → 85% → 98% (87% recovery)
✓ Resilience: +12%
⚠ Cost: +8%
⚠ Sustainability: -4%
```

## Why This Matters

Traditional supply chain systems:
- React slowly to disruptions
- Optimize single objectives in isolation
- Require manual intervention
- Lack transparency in decisions

ChainSense AI:
- Detects and responds automatically
- Balances multiple objectives simultaneously
- Acts autonomously without approval
- Explains every decision transparently

## Documentation

- **README.md** - Full documentation with installation, usage, architecture
- **QUICKSTART.md** - 3-step guide to run your first simulation
- **ARCHITECTURE.md** - Deep dive into system design and data flow
- **HACKATHON_SUBMISSION.md** - Why this project stands out for judges

## Use Cases

- **Manufacturing** - Production disruption response
- **Retail** - Inventory optimization during demand surges
- **Logistics** - Route optimization during weather events
- **E-commerce** - Fulfillment strategy during peak seasons
- **Healthcare** - Medical supply chain resilience

## Future Enhancements

- Real-time IoT sensor integration
- Predictive disruption forecasting
- Multi-agent collaboration
- Historical learning and optimization
- ERP system integration

## Demo Video (Recommended)

Record a 2-minute demo showing:
1. Opening the dashboard
2. Configuring Gemini API key
3. Running simulation
4. Showing autonomous decision-making
5. Explaining the results

## Contact

**Project:** ChainSense AI
**Category:** Action Era AI / Supply Chain Optimization
**Hackathon:** Google Gemini 3 Hackathon
**License:** MIT

---

**Built with ❤️ for the future of autonomous AI systems**
