# ChainSense AI

> Autonomous supply-chain decision intelligence combining simulation, multi-objective optimization, and Gemini-powered reasoning.

## Overview

**ChainSense AI** is an AI-powered decision intelligence system for exploring supply-chain strategies under disruption.

Instead of treating an LLM as a standalone chatbot, the system separates:

1. **Simulation** — models disruption scenarios.
2. **Optimization** — generates trade-offs using NSGA-II.
3. **Reasoning** — interprets computed outcomes and produces explanations.
4. **Visualization** — lets users explore scenarios and decision metrics.

The project was developed for the **Google DeepMind Gemini 3 Hackathon**.

## Problem

Supply-chain decisions often involve competing objectives:

- Reduce operational cost
- Maintain service levels
- Improve resilience
- Reduce environmental impact

Disruptions such as transport failures, capacity reductions, and cost changes make static planning approaches difficult to adapt.

ChainSense AI explores a workflow where optimization produces candidate strategies and an AI reasoning layer explains those results in context.

## Architecture

```text
User
 ↓
React Interface
 ↓
Scenario / Disruption Input
 ↓
Simulation Engine
 ↓
NSGA-II Optimization
 ↓
Pareto Trade-offs
 ↓
Gemini Reasoning Layer
 ↓
Explainable Strategy
```

### Important design decision

Gemini is **not used to perform the mathematical optimization**.

The optimization layer computes candidate solutions; Gemini is used to interpret the results, reason about the scenario, and communicate the trade-offs.

## Optimization Objectives

The system considers trade-offs involving:

- Cost
- Service level
- Resilience
- Sustainability

The multi-objective approach allows multiple Pareto-optimal strategies to be explored instead of forcing a single objective too early.

## Example Scenarios

The prototype includes disruption-oriented scenarios such as:

- Transport capacity reductions
- Logistics failures
- Cost increases
- Sustainability-priority planning

## Tech Stack

- Python
- NSGA-II
- NumPy
- Pandas
- Google Gemini API
- React
- REST APIs
- Chart.js / Recharts
- Git / GitHub

## Project Structure

```text
backend/
├── simulation/
├── optimization/
├── gemini_agent/
└── api/

frontend/
├── components/
├── pages/
└── visualizations/

docs/
└── technical_report.pdf
```

## Project Status

This is a prototype focused on demonstrating the interaction between **optimization, simulation, and AI reasoning** for supply-chain decision support.

## Future Work

- Real-time logistics data integration
- IoT / operational data feeds
- Longer-horizon autonomous planning
- Feedback-driven decision loops
- Production-scale deployment

## Author

**Shravani Ashish Chavan**

Full Stack Developer | AI / Product Engineering

GitHub: [@shraaaa17](https://github.com/shraaaa17)
