# 🕵️ AgentX: Lightweight Observability for AI Agents

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/Framework-Streamlit-orange?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite" alt="SQLite">
</p>

**AgentX** is a simple, open-source tracing tool designed to bring visibility to multi-agent AI workflows. It allows developers to trace, visualize, and debug agent steps with zero configuration.

---

## 🚀 Why AgentX?
Multi-agent frameworks (like LangGraph or CrewAI) often act as "black boxes." When a workflow fails at step 3, it's hard to know why. AgentX solves this by:
*   **Auto-tracing** every function call (inputs, outputs, latency).
*   **Visualizing** the workflow in a local dashboard.
*   **Enabling Replay** of failed steps from saved checkpoints.

## ✨ Features
*   ⚡ **One-line Integration:** Just add `@trace` to any Python function.
*   📊 **Visual Dashboard:** See a timeline of agent steps, token usage, and errors.
*   💾 **Local-First:** All data is stored in a local SQLite file (`agentx_traces.db`). Your data never leaves your machine.
*   🔄 **Debug & Replay:** Re-run specific failed steps with their original inputs.

## 🎥 Demo
*(Replace this link with a screenshot or GIF of your dashboard once you upload one!)*
![AgentX Dashboard Demo](https://via.placeholder.com/800x400.png?text=AgentX+Dashboard+Preview)

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/agentx.git
cd agentx
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
pip install streamlit
```

## 🚀 Quick Start

### 1. Trace your Agent
Create a Python file (e.g., `my_agent.py`) and use the `@trace` decorator:

```python
from agentx import trace
import time

@trace
def fetch_data():
    time.sleep(1)
    return {"user": "Nagesha", "id": 101}

@trace
def process_data(data):
    return f"Processed data for {data['user']}"

if __name__ == "__main__":
    data = fetch_data()
    process_data(data)
```

### 2. Run your Agent
```bash
python my_agent.py
```

### 3. View the Dashboard
Open the visual interface to see your traces:
```bash
streamlit run dashboard/app.py
```

## 🏗️ Project Structure
```text
agentx/
├── agentx/              # The core library
│   ├── __init__.py
│   ├── core.py          # Database engine (SQLite)
│   └── tracer.py        # The @trace decorator
├── dashboard/           # The Streamlit UI
│   └── app.py
├── test_agent.py        # Example usage
└── README.md
```

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License
This project is licensed under the MIT License.
