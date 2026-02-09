# ChainSense AI - Quick Start Guide

## Prerequisites

- Python 3.9+
- Node.js 18+
- Gemini API Key from [Google AI Studio](https://aistudio.google.com/apikey)

## Step 1: Get Your Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click "Get API Key"
4. Copy your API key

## Step 2: Start the Backend

```bash
# Option 1: Use the startup script (recommended)
chmod +x start-backend.sh
./start-backend.sh

# Option 2: Manual setup
cd backend
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here
python main.py
```

Backend will run on `http://localhost:8000`

## Step 3: Start the Frontend

Open a new terminal:

```bash
# Option 1: Use the startup script (recommended)
chmod +x start-frontend.sh
./start-frontend.sh

# Option 2: Manual setup
npm install
npm run dev
```

Frontend will run on `http://localhost:5173`

## Step 4: Run Your First Simulation

1. Open browser to `http://localhost:5173`
2. Click **"Configure"** button
3. Enter your Gemini API key
4. (Optional) Select a disruption type or leave as "Random"
5. Click **"Run Simulation"**

## What Happens Next?

The system will:

1. **Calculate Baseline** - Measure normal supply chain performance
2. **Inject Disruption** - Simulate a real-world event (weather, capacity loss, etc.)
3. **Call Gemini 3** - AI analyzes the situation and decides optimal strategy
4. **Apply Decision** - System executes the chosen action
5. **Show Results** - Compare before/after metrics

## Example Output

```
🚀 CHAINSENSE AI - AUTONOMOUS SUPPLY CHAIN DECISION SYSTEM
=========================================================

📊 Calculating baseline metrics...
✅ Baseline calculated:
   - Total Cost: $49,750.00
   - Service Level: 100.0%
   - Resilience Score: 75.0
   - Sustainability Score: 82.5

🌩 Generating disruption event...
⚠️  Disruption: Severe Weather Event
   - Severity: HIGH
   - Impact: 52.3%
   - Description: Severe weather conditions have impacted routes

🤖 Calling Gemini strategic reasoning agent...
✅ Decision received:
   - Action: REROUTE
   - Confidence: 0.87
   - Rationale: Service level at risk, activating backup routes...

⚙️  Applying decision: REROUTE...
✅ Post-decision metrics:
   - Total Cost: $53,200.00
   - Service Level: 98.5%
   - Resilience Score: 82.0
   - Sustainability Score: 78.0
```

## Troubleshooting

### Backend won't start
- Check Python version: `python3 --version` (should be 3.9+)
- Install dependencies: `pip install -r backend/requirements.txt`
- Verify API key is set: `echo $GEMINI_API_KEY`

### Frontend won't start
- Check Node version: `node --version` (should be 18+)
- Clear cache: `rm -rf node_modules && npm install`
- Check port availability: `lsof -i :5173`

### Gemini API errors
- Verify API key is correct
- Check API quota at [Google AI Studio](https://aistudio.google.com)
- System will use fallback decision if API fails

## Next Steps

- Try different disruption types
- Analyze multi-objective trade-offs
- Read the full README for architecture details
- Explore the code in `backend/` and `src/`

## Support

For issues or questions:
- Check the main README.md
- Review backend logs
- Open browser console (F12) for frontend errors

---

**ChainSense AI** - Autonomous supply chain decisions powered by Gemini 3
