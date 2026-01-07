# Test OpenAgent Project

A practical demonstration of the OpenAgent SDK for AI Agent development and task management.

## Quick Start

```bash
# Install the SDK from GitHub
pip install git+https://github.com/ChrisXHL/openagent-sdk.git

# Or from PyPI (when published)
pip install openagent-sdk

# Run the demo
python main.py
```

## What's Inside

| File | Description |
|------|-------------|
| `main.py` | Interactive demo - try all features |
| `agent_demo.py` | AI Agent workflow example |
| `session_demo.py` | Multi-session state management |
| `web_demo.py` | Web UI launcher |
| `api_demo.py` | REST API example |

## Features Demonstrated

### 1. Basic Task Management
```python
from openagent import OpenAgentEngine

engine = OpenAgentEngine(workspace="./.agent")
engine.create_plan("Build a web app", ["Design", "Implement", "Test"])
engine.start_phase("Design")
```

### 2. Decision Tracking
```python
engine.add_decision(
    decision="Use FastAPI",
    rationale="High performance, easy to use, great docs"
)
```

### 3. Notes & Progress
```python
engine.add_note("Completed user authentication", section="Progress")
engine.add_note("API endpoints defined", section="Design")
```

### 4. MCP Server (for Claude Agent)
```bash
python -m openagent.mcp.server
```

### 5. Web UI
```bash
python web_demo.py
# Open http://localhost:5000
```

## Project Structure

```
test_openagent_project/
├── README.md
├── main.py              # Interactive demo
├── agent_demo.py        # AI Agent example
├── session_demo.py      # Session management
├── web_demo.py          # Web UI demo
├── api_demo.py          # REST API demo
├── requirements.txt
└── .agent/              # State storage (auto-created)
```

## Running the Demo

```bash
cd test_openagent_project
pip install -e .
python main.py
```

Follow the interactive prompts to explore all features!

## Next Steps

- Read the full docs: https://github.com/ChrisXHL/openagent-sdk
- Try the Web UI: `python web_demo.py`
- Integrate into your own Agent: `from openagent import OpenAgentEngine`
