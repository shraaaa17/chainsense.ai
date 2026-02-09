ChainSense AI

### Autonomous Supply Chain Decision Intelligence using Gemini 3

---

## 🚀 Overview

**ChainSense AI** is an AI-powered decision intelligence system designed to help supply chains adapt to real-world disruptions such as transport failures, capacity reductions, and sustainability trade-offs.

Rather than acting as a static dashboard or chatbot, ChainSense AI combines **multi-objective optimization**, **simulation**, and **Gemini 3–powered reasoning** to generate explainable, disruption-aware strategies in complex logistics environments.

This project was developed as part of the **Google DeepMind Gemini 3 Hackathon**, aligned with the vision of the *Action Era*—where AI systems reason, plan, and explain decisions across long-horizon tasks.

---

## 🎯 Problem Statement

Modern supply chains operate under uncertainty and conflicting objectives:

* Minimizing cost
* Maintaining high service levels
* Ensuring resilience against disruptions
* Reducing environmental impact

Traditional systems rely on static rules or single-objective optimization, making them brittle during disruptions such as weather events, geopolitical instability, or infrastructure failures.

**ChainSense AI** addresses this gap by enabling **multi-objective, disruption-aware decision-making** with transparent AI explanations.

---

## 🧠 Solution Approach

The system integrates four core layers:

1. **Simulation Engine**
   Models real-world supply chain disruptions (capacity loss, transport failure, cost spikes).

2. **Optimization Layer (NSGA-II)**
   Generates Pareto-optimal solutions balancing cost, service level, resilience, and sustainability.

3. **Gemini 3 Reasoning Layer**
   Interprets optimization outcomes, reasons over disruption context, and generates explainable strategy recommendations.

4. **Interactive Frontend (React)**
   Allows users to explore scenarios, visualize trade-offs, and understand AI-driven decisions.

> ⚠️ Note: Gemini 3 does **not** perform mathematical optimization.
> It acts as an autonomous reasoning and explanation engine on top of computed results.

---

## 📐 Mathematical Model

The supply chain decision problem is formulated as a weighted multi-objective optimization:

[
\min Z = w_c C + w_s (1 - SL) + w_r (1 - R) + w_e E
]

Where:

* (C) = Total operational cost
* (SL) = Service level
* (R) = Resilience score
* (E) = Sustainability impact
* (w_c, w_s, w_r, w_e) = Priority weights

This formulation captures real-world trade-offs inherent in supply chain planning.

---

## 🔁 Pre-Built Demo Scenarios

To enable fast evaluation and reproducibility, the system includes predefined scenarios such as:

* 🚆 Rail disruption with reduced transport capacity
* 🌪 Climate-induced logistics failures
* 📈 Cost surge due to fuel or infrastructure constraints
* 🌱 Sustainability-priority planning

These scenarios allow users and judges to observe system behavior without manual configuration.

---

## 🧩 Gemini 3 Integration

Gemini 3 is used as a **decision intelligence layer**, not a chatbot.

### Gemini 3 responsibilities:

* Understand disruption context
* Analyze optimization trade-offs
* Generate natural-language strategy explanations
* Validate decisions under uncertainty
* Support autonomous reasoning aligned with the *Action Era*

This enables explainable AI-driven decisions rather than opaque algorithmic outputs.

---

## 🖥 User Interface

The React-based UI provides:

* Scenario selection (pre-built & custom)
* Visualization of optimization metrics
* Trade-off exploration
* AI-generated explanations
* Clear separation between simulation, optimization, and reasoning

---

## 🧪 Performance Metrics

The system evaluates decisions using:

* Total Cost
* Service Level (%)
* Resilience Score
* Sustainability Impact

These metrics allow objective comparison across scenarios.

---

## 🛠 Tech Stack

* Python
* NSGA-II (Multi-Objective Genetic Algorithm)
* NumPy
* Pandas
* Google Gemini 3 API
* React.js
* REST APIs
* Chart.js / Recharts
* Markdown
* LaTeX
* Git & GitHub

---

## 📂 Project Structure

```
/backend
  ├─ simulation/
  ├─ optimization/
  ├─ gemini_agent/
  └─ api/

/frontend
  ├─ components/
  ├─ pages/
  └─ visualizations/

/docs
  └─ technical_report.pdf
```

---

## 🧭 Future Work

* Real-time data integration (IoT, logistics APIs)
* Multi-day autonomous planning agents
* Live decision loops with feedback
* Industry-scale deployment

---

## 📌 Hackathon Alignment

This project directly aligns with Gemini 3 Hackathon goals by:

* Moving beyond prompt-based interfaces
* Demonstrating autonomous reasoning
* Combining optimization with AI intelligence
* Providing explainable, real-world impact


