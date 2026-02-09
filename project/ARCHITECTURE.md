# ChainSense AI - Architecture Documentation

## System Overview

ChainSense AI is built as a modular, production-ready system with clear separation of concerns.

## Component Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           ChainSense AI System                           │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                              Frontend Layer                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │
│  │   Metric    │  │ Disruption  │  │  Decision   │  │ Comparison  │   │
│  │    Cards    │  │    Panel    │  │    Panel    │  │    Chart    │   │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘   │
│                                                                           │
│                          React + TypeScript                              │
│                          Tailwind CSS + Lucide                           │
│                                                                           │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ HTTP/JSON
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              Backend Layer                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│                          FastAPI REST API                                │
│                                                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                     Orchestrator Controller                       │  │
│  │                                                                   │  │
│  │  1. Load scenario from JSON                                      │  │
│  │  2. Calculate baseline metrics                                   │  │
│  │  3. Inject disruption event                                      │  │
│  │  4. Recalculate metrics (post-disruption)                        │  │
│  │  5. Call Gemini for strategic decision                           │  │
│  │  6. Apply decision to scenario                                   │  │
│  │  7. Calculate final metrics                                      │  │
│  │  8. Return complete results                                      │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│           │                    │                    │                    │
│           ▼                    ▼                    ▼                    │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐        │
│  │   Disruption    │  │   Simulation    │  │  Gemini Agent   │        │
│  │     Engine      │  │     Modules     │  │                 │        │
│  │                 │  │                 │  │  • Prompts      │        │
│  │  • Weather      │  │  • Cost         │  │  • API Client   │        │
│  │  • Capacity     │  │  • Service      │  │  • Retry Logic  │        │
│  │  • Routes       │  │  • Resilience   │  │  • Validation   │        │
│  │  • Demand       │  │  • Sustainability│  │  • Fallback     │        │
│  │  • Supplier     │  │                 │  │                 │        │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘        │
│                                                     │                    │
└─────────────────────────────────────────────────────┼───────────────────┘
                                                      │
                                                      │ HTTPS/JSON
                                                      ▼
                                            ┌─────────────────┐
                                            │   Gemini 3 API  │
                                            │                 │
                                            │ Google AI Studio│
                                            └─────────────────┘
```

## Data Flow

### 1. Simulation Cycle

```
User Click "Run Simulation"
    │
    ▼
[Frontend] POST /api/simulation/run
    │
    ▼
[Backend] Orchestrator.run_full_cycle()
    │
    ├─▶ Load scenario.json
    │
    ├─▶ Calculate baseline metrics
    │   ├─▶ cost.calculate_total_cost()
    │   ├─▶ service.calculate_service_level()
    │   ├─▶ resilience.calculate_resilience_metrics()
    │   └─▶ sustainability.calculate_sustainability_metrics()
    │
    ├─▶ Inject disruption
    │   ├─▶ disruption_engine.generate_disruption()
    │   └─▶ disruption_engine.apply_disruption()
    │
    ├─▶ Recalculate metrics (disrupted state)
    │
    ├─▶ Call Gemini for decision
    │   ├─▶ Build system state summary
    │   ├─▶ Calculate metrics delta
    │   ├─▶ Format prompt with context
    │   ├─▶ Call Gemini API (with retry)
    │   ├─▶ Parse JSON response
    │   ├─▶ Validate decision structure
    │   └─▶ Return decision or fallback
    │
    ├─▶ Apply decision
    │   ├─▶ REROUTE: Activate backup routes
    │   ├─▶ REALLOCATE: Redistribute inventory
    │   ├─▶ BUFFER: Increase safety stock
    │   └─▶ HOLD: No action
    │
    ├─▶ Calculate final metrics
    │
    └─▶ Return complete result
        │
        ▼
[Frontend] Display results
    ├─▶ Update metric cards
    ├─▶ Show disruption details
    ├─▶ Display AI decision
    └─▶ Render comparison chart
```

## Module Responsibilities

### Backend Modules

#### 1. Orchestrator (`orchestrator/controller.py`)
- **Purpose:** Main decision loop controller
- **Responsibilities:**
  - Coordinate all system components
  - Manage simulation lifecycle
  - Handle state transitions
  - Calculate metric deltas
  - Log decision history

#### 2. Disruption Engine (`disruption/disruption_engine.py`)
- **Purpose:** Generate and apply disruptions
- **Responsibilities:**
  - Define disruption types
  - Generate random or specific events
  - Modify scenario state
  - Calculate disruption impact
  - Track affected components

#### 3. Simulation Modules (`simulation/`)

**Cost Module (`cost.py`):**
- Transport cost calculation
- Storage cost calculation
- Unmet demand penalty
- Total cost aggregation

**Service Module (`service.py`):**
- Service level percentage
- Demand fulfillment tracking
- Capacity utilization
- Warehouse performance

**Resilience Module (`resilience.py`):**
- Network redundancy scoring
- Capacity resilience assessment
- Disruption impact analysis
- Recovery potential calculation

**Sustainability Module (`sustainability.py`):**
- CO2 emissions calculation
- Transport mode efficiency
- Carbon footprint scoring
- Environmental impact rating

#### 4. Gemini Agent (`gemini/agent.py`)
- **Purpose:** Strategic reasoning interface
- **Responsibilities:**
  - Format decision prompts
  - Call Gemini API
  - Handle retries and rate limits
  - Parse and validate responses
  - Provide fallback decisions

#### 5. FastAPI Main (`main.py`)
- **Purpose:** REST API server
- **Responsibilities:**
  - Route handling
  - Request validation
  - CORS configuration
  - Error handling
  - API documentation

### Frontend Components

#### 1. App (`App.tsx`)
- Main application component
- State management
- API communication
- Configuration handling

#### 2. MetricCard (`MetricCard.tsx`)
- Display individual metrics
- Show trend indicators
- Format values appropriately
- Color-coded by metric type

#### 3. DisruptionPanel (`DisruptionPanel.tsx`)
- Show disruption details
- Display severity levels
- Icon-based visualization
- Impact description

#### 4. DecisionPanel (`DecisionPanel.tsx`)
- Display AI decision
- Show confidence score
- Present rationale
- Indicate fallback status

#### 5. ComparisonChart (`ComparisonChart.tsx`)
- Before/after visualization
- Recovery percentage
- Horizontal bar charts
- Color-coded metrics

## Decision Making Process

### Gemini Prompt Structure

```
1. System State Summary
   - Active routes / total routes
   - Warehouse utilization
   - Service level
   - Disruption details

2. Metrics Delta
   - Cost: before → after (change %)
   - Service: before → after (change %)
   - Resilience: before → after (change %)
   - Sustainability: before → after (change %)

3. Available Actions
   - REROUTE: Activate backup routes
   - REALLOCATE: Redistribute inventory
   - BUFFER: Increase safety stock
   - HOLD: No action

4. Objective Priorities
   - Service Level: 40% (CRITICAL)
   - Cost Efficiency: 30% (HIGH)
   - Resilience: 20% (HIGH)
   - Sustainability: 10% (MEDIUM)
```

### Decision Validation

```python
def validate_decision(decision):
    required_fields = [
        'decision',      # Must be REROUTE|REALLOCATE|BUFFER|HOLD
        'confidence',    # Must be float 0.0-1.0
        'rationale',     # Must be non-empty string
        'risk_acknowledged'  # Must be boolean
    ]

    for field in required_fields:
        if field not in decision:
            return False

    return True
```

### Fallback Logic

```python
if service_drop > 10%:
    decision = REROUTE
elif cost_increase > 20%:
    decision = REALLOCATE
else:
    decision = HOLD

confidence = 0.5
fallback = True
```

## Error Handling

### Gemini API Errors

1. **Retry with exponential backoff**
   - Attempt 1: immediate
   - Attempt 2: wait 2 seconds
   - Attempt 3: wait 4 seconds

2. **Fallback decision**
   - Analyze metrics delta
   - Choose safe strategy
   - Mark as fallback

3. **User notification**
   - Display fallback indicator
   - Show rationale
   - Log error details

### Network Errors

- Timeout handling (120s default)
- Connection retry logic
- Clear error messages
- Graceful degradation

## Scalability Considerations

### Current Design
- Single orchestrator instance
- In-memory state management
- Synchronous decision loop

### Future Enhancements
- Distributed orchestration
- Event-driven architecture
- Redis for state management
- Async decision processing
- Multi-agent coordination

## Security

### API Key Management
- Environment variables only
- Never logged or exposed
- User-provided keys accepted
- Validated before use

### Data Privacy
- No PII collection
- Scenario data is synthetic
- No external data storage
- Local execution

## Performance

### Backend
- FastAPI async capabilities
- Efficient JSON parsing
- Minimal memory footprint
- Fast simulation calculations

### Frontend
- Lazy loading components
- Optimized re-renders
- Efficient state updates
- Responsive design

## Testing Strategy

### Unit Tests (Recommended)
- Simulation module calculations
- Disruption generation logic
- Decision validation
- Metric delta calculations

### Integration Tests (Recommended)
- Full simulation cycle
- API endpoint testing
- Gemini mock responses
- Error handling scenarios

### End-to-End Tests (Recommended)
- User workflow testing
- Frontend-backend integration
- Error recovery testing
- Performance benchmarking

## Deployment

### Local Development
```bash
# Backend
cd backend
python main.py

# Frontend
npm run dev
```

### Production (Recommended)
```bash
# Backend
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Frontend
npm run build
serve -s dist
```

### Docker (Future)
```dockerfile
# Multi-stage build
# Backend + Frontend in single container
# Environment variable configuration
```

## Monitoring & Observability

### Logging
- Structured logging format
- Decision history tracking
- Error stack traces
- Performance metrics

### Metrics (Future)
- Request latency
- Gemini API response time
- Decision accuracy tracking
- System throughput

---

**ChainSense AI Architecture** - Built for scalability, maintainability, and production readiness.
