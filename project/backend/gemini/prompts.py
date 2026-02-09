"""
Gemini prompt templates for strategic decision-making
"""


def create_decision_prompt(system_state, metrics_delta, available_actions, objective_priorities):
    """Create a structured prompt for Gemini strategic reasoning"""

    prompt = f"""You are an autonomous AI supply chain decision agent. Your role is to analyze disruptions and select optimal recovery strategies based on multi-objective optimization.

## CURRENT SYSTEM STATE

**Supply Chain Status:**
- Active Routes: {system_state.get('active_routes', 0)} / {system_state.get('total_routes', 0)}
- Warehouse Capacity Utilization: {system_state.get('warehouse_utilization', 0):.1f}%
- Service Level: {system_state.get('service_level', 0):.1f}%

**Disruption Detected:**
- Type: {system_state.get('disruption_type', 'Unknown')}
- Severity: {system_state.get('disruption_severity', 'Unknown')}
- Impact: {system_state.get('disruption_description', 'No description')}

## METRICS IMPACT (Before → After)

**Cost:**
- Before: ${metrics_delta.get('cost_before', 0):,.2f}
- After: ${metrics_delta.get('cost_after', 0):,.2f}
- Change: {metrics_delta.get('cost_change_pct', 0):+.1f}%

**Service Level:**
- Before: {metrics_delta.get('service_before', 0):.1f}%
- After: {metrics_delta.get('service_after', 0):.1f}%
- Change: {metrics_delta.get('service_change_pct', 0):+.1f}%

**Resilience Score:**
- Before: {metrics_delta.get('resilience_before', 0):.1f}
- After: {metrics_delta.get('resilience_after', 0):.1f}
- Change: {metrics_delta.get('resilience_change_pct', 0):+.1f}%

**Sustainability Score:**
- Before: {metrics_delta.get('sustainability_before', 0):.1f}
- After: {metrics_delta.get('sustainability_after', 0):.1f}
- Change: {metrics_delta.get('sustainability_change_pct', 0):+.1f}%

## AVAILABLE ACTIONS

{available_actions}

## OBJECTIVE PRIORITIES

{objective_priorities}

## YOUR TASK

Analyze the disruption impact and multi-objective trade-offs. Select the optimal recovery strategy.

**Decision Criteria:**
1. Minimize service level degradation
2. Balance cost vs. resilience trade-offs
3. Consider sustainability when possible
4. Ensure network remains operational

**Response Format (STRICT JSON):**
```json
{{
  "decision": "REROUTE | REALLOCATE | BUFFER | HOLD",
  "confidence": 0.85,
  "rationale": "Brief explanation of why this strategy optimizes the multi-objective function given current constraints",
  "risk_acknowledged": true
}}
```

**Decision Options:**
- **REROUTE**: Activate alternative routes to bypass disrupted paths
- **REALLOCATE**: Redistribute inventory to balance supply-demand gaps
- **BUFFER**: Increase buffer stock to absorb future disruptions
- **HOLD**: Maintain current configuration if disruption is manageable

Respond ONLY with valid JSON. No additional text."""

    return prompt


def create_action_descriptions():
    """Return formatted descriptions of available actions"""
    return """
- **REROUTE**: Activate backup routes to maintain connectivity
  - Pro: Maintains service level, improves resilience
  - Con: May increase cost and emissions

- **REALLOCATE**: Redistribute inventory across warehouses
  - Pro: Optimizes demand fulfillment, reduces service gaps
  - Con: May increase transport costs temporarily

- **BUFFER**: Increase safety stock levels
  - Pro: Improves resilience to future disruptions
  - Con: Increases storage costs

- **HOLD**: No immediate action - monitor situation
  - Pro: No additional costs
  - Con: Risk of service degradation if disruption worsens
"""


def create_objective_priorities():
    """Return formatted objective priorities"""
    return """
1. **Service Level** (Priority: CRITICAL)
   - Target: ≥ 95%
   - Weight: 40%

2. **Cost Efficiency** (Priority: HIGH)
   - Target: Minimize total cost
   - Weight: 30%

3. **Resilience** (Priority: HIGH)
   - Target: Maintain redundancy ≥ 70%
   - Weight: 20%

4. **Sustainability** (Priority: MEDIUM)
   - Target: Carbon score ≥ 60
   - Weight: 10%
"""
