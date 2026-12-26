# 🕵️ AgentX: AI Agent Observability & Debugging Platform

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/Framework-Streamlit-orange?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite" alt="SQLite">
</p>

**AgentX** is a lightweight, open-source tool that brings "Stock Market" style visibility to your AI agent workflows. It traces every step, explains failures in plain English, and allows you to replay errors instantly.

---

## 🚀 Why AgentX?
Building multi-agent systems is like managing a stock portfolio—you need to know what's up, what's down, and why. AgentX solves the "Black Box" problem by:
*   **Auto-tracing** inputs, outputs, and latency for every agent step.
*   **Visualizing** performance with green/red success signals.
*   **Explaining** errors in non-technical language (e.g., "Network Lag" instead of "TimeoutError").
*   **Generating** downloadable executive reports for stakeholders.

## ✨ Key Features
*   📈 **Market-Style Dashboard:** Real-time metrics showing success rates and response times.
*   📄 **Plain English Reports:** One-click download of failure analysis and solutions.
*   🔄 **Instant Replay:** Re-run failed steps with their original data to debug faster.
*   💾 **Local-First Privacy:** All data stays in your local `agentx_traces.db`.

## 🎥 Dashboard Preview
*(Add a screenshot of your dashboard here showing the Green/Red metrics)*
![AgentX Executive Dashboard](https://via.placeholder.com/800x400.png?text=AgentX+Executive+Dashboard)

## 🛠️ Installation & Setup

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/agentx.git
cd agentx
```

2. **Install dependencies:**
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
pip install -e .
```

## 🚀 Quick Start

### 1. Trace Your Agents
Simply add the `@trace` decorator to any function:
```python
from agentx import trace

@trace
def my_ai_agent():
    return {"result": "success"}
```

### 2. Run the Stress Test (25+ Scenarios)
Test the system with various API limits, memory errors, and logic failures:
```bash
python stress_test.py
```

### 3. Launch the Executive Dashboard
```bash
streamlit run dashboard/app.py
```

## 📊 Understanding the Dashboard

| Feature | Description |
| :--- | :--- |
| **Live Market Status** | Shows total agents, success rate, and avg response time. |
| **Failure Analysis** | Explains *why* an agent failed (e.g., "Token Limit Exceeded"). |
| **Actionable Solutions** | Provides plain-English fixes for every error. |
| **Executive Report** | A downloadable `.txt` summary for managers and clients. |

## 🏗️ Project Structure
```text
agentx/
├── agentx/              # Core Library
│   ├── core.py          # Database Engine
│   └── tracer.py        # Tracing Decorator
├── dashboard/           # UI Layer
│   └── app.py           # Streamlit Executive Dashboard
├── stress_test.py       # 25+ Scenario Test Suite
├── setup.py             # Packaging Config
└── README.md
```

## 🤝 Contributing
We welcome contributions! If you have ideas for new integrations (like LangChain or CrewAI), please open an issue.

## 📄 License
This project is licensed under the MIT License.
