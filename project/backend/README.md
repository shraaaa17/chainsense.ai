# ChainSense AI Backend

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variable
export GEMINI_API_KEY=your_key_here

# Run server
python main.py
```

Server runs on `http://localhost:8000`

## API Documentation

Once running, visit:
- API docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## Testing Locally

```bash
# Test health endpoint
curl http://localhost:8000/api/health

# Run simulation
curl -X POST http://localhost:8000/api/simulation/run \
  -H "Content-Type: application/json" \
  -d '{"disruption_type": "weather", "gemini_api_key": "your_key"}'
```

## Module Descriptions

- **data/**: Supply chain scenario configuration
- **disruption/**: Disruption event generation
- **simulation/**: Mathematical metric calculations
- **gemini/**: Gemini 3 agent integration
- **orchestrator/**: Main decision loop controller
- **main.py**: FastAPI application entry point
