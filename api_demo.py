#!/usr/bin/env python3
"""
REST API Demo

Demonstrates how to use the OpenAgent REST API.
"""

import sys
import time
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "openagent-sdk"))

from openagent import run_server

# Demo data to populate
DEMO_DATA = {
    "plan": {
        "goal": "Build Machine Learning Pipeline",
        "phases": ["Data Collection", "Preprocessing", "Model Training", "Evaluation", "Deployment"]
    },
    "decisions": [
        {"decision": "Use pandas", "rationale": "Industry standard for data manipulation"},
        {"decision": "Use scikit-learn", "rationale": "Great for prototyping, good baseline models"},
        {"decision": "Use MLflow", "rationale": "Experiment tracking, model registry"},
    ],
    "notes": [
        {"content": "Dataset: 100K customer records", "section": "Data"},
        {"content": "Target: Churn prediction", "section": "ML"},
        {"content": "Baseline accuracy: 72%", "section": "Evaluation"},
    ]
}


def populate_demo_data():
    """Populate demo data using requests."""
    import requests

    base_url = "http://localhost:8080"

    print("📦 Populating demo data...")

    # Create plan
    resp = requests.post(f"{base_url}/api/plan", json=DEMO_DATA["plan"])
    print(f"   ✅ Plan created: {resp.json().get('goal', 'Error')}")

    # Add decisions
    for decision in DEMO_DATA["decisions"]:
        resp = requests.post(f"{base_url}/api/decisions", json=decision)
        print(f"   ✅ Decision: {decision['decision']}")

    # Add notes
    for note in DEMO_DATA["notes"]:
        resp = requests.post(f"{base_url}/api/notes", json=note)
        print(f"   ✅ Note: {note['content'][:30]}...")

    print("\n📊 All data populated!")


def run_api_demo():
    """Run the API demo."""
    print("=" * 60)
    print("  OpenAgent SDK - REST API Demo")
    print("=" * 60)

    # Start server in background
    print("\n🌐 Starting API Server on port 8080...")
    server_thread = threading.Thread(
        target=run_server,
        kwargs={"host": "0.0.0.0", "port": 8080, "workspace": "./.agent_api_demo"},
        daemon=True
    )
    server_thread.start()

    # Wait for server to start
    print("   Waiting for server...")
    time.sleep(2)

    # Check if server is running
    try:
        import requests
        resp = requests.get("http://localhost:8080/api/status")
        print("   ✅ Server is running!\n")
    except requests.exceptions.ConnectionError:
        print("   ❌ Server failed to start")
        return

    # Populate demo data
    populate_demo_data()

    # Show API endpoints
    print("\n📡 Available API Endpoints:")
    print("""
    GET  /api/status           - Get current status
    POST /api/plan             - Create a plan
    POST /api/phase/start      - Start a phase
    POST /api/phase/complete   - Complete a phase
    GET  /api/notes            - Get all notes
    POST /api/notes            - Add a note
    GET  /api/decisions        - Get all decisions
    POST /api/decisions        - Add a decision
    GET  /api/errors           - Get all errors
    POST /api/errors           - Log an error
    POST /api/clear            - Clear all data
    """)

    # Show example curl commands
    print("💡 Example curl commands:")
    print("""
    # Get status
    curl http://localhost:8080/api/status

    # Create plan
    curl -X POST http://localhost:8080/api/plan \\
        -H "Content-Type: application/json" \\
        -d '{"goal": "My Project", "phases": ["A", "B", "C"]}'

    # Add decision
    curl -X POST http://localhost:8080/api/decisions \\
        -H "Content-Type: application/json" \\
        -d '{"decision": "Use FastAPI", "rationale": "High performance"}'
    """)

    print("\n🛑 Press Ctrl+C to stop the server")
    print("=" * 60)

    # Keep running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Server stopped")


if __name__ == "__main__":
    run_api_demo()
