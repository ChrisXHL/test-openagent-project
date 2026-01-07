#!/usr/bin/env python3
"""
OpenAgent SDK Interactive Demo

This script demonstrates all the key features of OpenAgent SDK
in an interactive, easy-to-understand way.
"""

import os
import sys
import json
from pathlib import Path

# Add parent dir to path so we can import openagent-sdk
sys.path.insert(0, str(Path(__file__).parent.parent / "openagent-sdk"))

from openagent import OpenAgentEngine, EngineConfig
from openagent import SQLiteStorage, MemoryStorage
from openagent.core.storage import Path


def print_header(title: str):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_section(title: str):
    """Print a section header."""
    print(f"\n📌 {title}")
    print("-" * 40)


def demo_basic_usage():
    """Demo 1: Basic usage with default JSON storage."""
    print_header("Demo 1: Basic Usage")

    # Initialize engine (creates .agent_state.json automatically)
    engine = OpenAgentEngine(
        config=EngineConfig(workspace="./.agent_demo_1")
    )

    # Create a plan
    print_section("Creating a task plan")
    engine.create_plan(
        goal="Build a REST API for Task Management",
        phases=["Design Database", "Design API", "Implement Endpoints", "Write Tests", "Documentation"]
    )
    print("✅ Created plan: Build a REST API for Task Management")

    # Show status
    status = engine.get_status()
    print(f"   Progress: {status.get('progress', 0):.0f}%")
    print(f"   Phases: {len(status['plan']['phases'])}")

    # Add decisions
    print_section("Recording architectural decisions")
    decisions = [
        ("Use SQLite for simplicity", "Easy setup, zero config, good for prototyping"),
        ("Use FastAPI framework", "High performance, automatic docs, type validation"),
        ("Use Pydantic for models", "Data validation, serialization, type safety"),
    ]
    for decision, rationale in decisions:
        engine.add_decision(decision=decision, rationale=rationale)
        print(f"   ✅ {decision}")

    # Add notes
    print_section("Adding notes")
    engine.add_note("Database schema designed", section="Design")
    engine.add_note("Endpoints: /tasks, /tasks/:id, /tasks/:id/complete", section="API")
    engine.add_note("Use JWT for authentication", section="Security")
    print("   ✅ Added 3 notes")

    # Navigate through phases
    print_section("Working through phases")
    engine.start_phase("Design Database")
    print("   Started: Design Database")

    engine.complete_phase("Design Database")
    engine.start_phase("Design API")
    print("   Completed: Design Database")

    engine.complete_phase("Design API")
    print("   Completed: Design API")

    # Show final status
    status = engine.get_status()
    print(f"\n📊 Final Status:")
    print(f"   Goal: {status['plan']['goal']}")
    print(f"   Progress: {status.get('progress', 0):.0f}%")
    print(f"   Current Phase: {status.get('current_phase', 'N/A')}")
    print(f"   Decisions: {status['decisions_count']}")
    print(f"   Notes: {status['notes_count']}")


def demo_sqlite_storage():
    """Demo 2: Using SQLite storage."""
    print_header("Demo 2: SQLite Storage")

    # Use SQLite for better performance
    db_path = Path("./.agent_demo_2/agent.db")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    storage = SQLiteStorage(db_path=db_path)
    engine = OpenAgentEngine(config=EngineConfig(workspace="./.agent_demo_2"))

    print("✅ Created SQLite storage at: ./.agent_demo_2/agent.db")

    # Create a plan
    engine.create_plan(
        goal="Build a Machine Learning Pipeline",
        phases=["Data Collection", "Data Preprocessing", "Model Training", "Evaluation", "Deployment"]
    )

    # Add decisions
    engine.add_decision(
        decision="Use pandas for data manipulation",
        rationale="Industry standard, integrates with sklearn"
    )
    engine.add_decision(
        decision="Use scikit-learn for initial model",
        rationale="Quick to prototype, good baseline"
    )
    engine.add_decision(
        decision="Use MLflow for experiment tracking",
        rationale="Great UI, easy to compare runs"
    )

    # Add notes
    engine.add_note("Dataset: 100K customer records", section="Data")
    engine.add_note("Target: Churn prediction (binary)", section="ML")
    engine.add_note("Baseline accuracy: 72%", section="Evaluation")

    # Show status
    status = engine.get_status()
    print(f"\n📊 ML Pipeline Status:")
    print(f"   Goal: {status['plan']['goal']}")
    print(f"   Progress: {status.get('progress', 0):.0f}%")
    print(f"   Decisions: {status['decisions_count']}")
    print(f"   Notes: {status['notes_count']}")


def demo_session_management():
    """Demo 3: Managing multiple sessions."""
    print_header("Demo 3: Multi-Session Management")

    # Create different sessions for different tasks
    sessions = {
        "feature-auth": (".agent_sessions/auth", "Implement Authentication"),
        "feature-api": (".agent_sessions/api", "Build REST API"),
        "feature-ui": (".agent_sessions/ui", "Build Frontend"),
    }

    for session_id, (workspace, goal) in sessions.items():
        engine = OpenAgentEngine(
            config=EngineConfig(workspace=workspace)
        )
        engine.create_plan(
            goal=goal,
            phases=["Design", "Implement", "Test", "Review"]
        )
        engine.add_decision(
            decision=f"Session: {session_id}",
            rationale=f"Working on {goal}"
        )
        print(f"✅ Created session: {session_id}")

    print(f"\n📁 Created {len(sessions)} sessions:")
    for session_id, (workspace, goal) in sessions.items():
        print(f"   - {session_id}: {goal}")


def demo_error_tracking():
    """Demo 4: Error logging and tracking."""
    print_header("Demo 4: Error Tracking")

    engine = OpenAgentEngine(
        config=EngineConfig(workspace="./.agent_demo_4")
    )

    engine.create_plan(
        goal="Debug Production Issues",
        phases=["Identify", "Analyze", "Fix", "Test", "Deploy"]
    )

    # Log some errors
    print_section("Logging errors")
    engine.log_error(
        error="Database connection timeout",
        resolution="Increased connection pool size from 10 to 50"
    )
    engine.log_error(
        error="Memory leak in data processing",
        resolution="Added proper cleanup in finally blocks"
    )
    engine.log_error(
        error="API response time > 5s",
        resolution="Added caching layer with Redis"
    )
    print("   ✅ Logged 3 errors with resolutions")

    # Show errors
    errors = engine.get_errors()
    print(f"\n📋 Error Log ({len(errors)} errors):")
    for err in errors:
        print(f"   ❌ {err['error']}")
        print(f"      ✅ {err['resolution']}")


def demo_status_report():
    """Generate a status report."""
    print_header("Demo 5: Generate Status Report")

    engine = OpenAgentEngine(
        config=EngineConfig(workspace="./.agent_demo_final")
    )

    # Create a comprehensive plan
    engine.create_plan(
        goal="Complete Web Application",
        phases=["Planning", "Design", "Development", "Testing", "Deployment"]
    )

    # Add lots of data
    for i in range(1, 6):
        engine.add_decision(
            decision=f"Decision {i}: Architectural choice",
            rationale=f"Rationale for decision {i}"
        )
        engine.add_note(f"Note {i}: Progress update", section="Progress")

    engine.start_phase("Development")
    engine.complete_phase("Planning")
    engine.complete_phase("Design")

    # Generate report
    status = engine.get_status()
    decisions = engine.get_decisions()
    notes = engine.get_notes()

    print("\n📊 PROJECT STATUS REPORT")
    print("=" * 40)
    print(f"Goal: {status['plan']['goal']}")
    progress = status.get('progress', 0)
    print(f"Progress: {progress:.0f}%")
    print(f"Current Phase: {status.get('current_phase', 'N/A')}")
    print(f"Completed Phases: {int(progress / 25)}/5")
    print(f"\nDecisions Made: {len(decisions)}")
    print(f"Notes: {len(notes)}")
    print(f"Errors: {status['errors_count']}")


def main():
    """Run all demos."""
    print("\n" + "🚀" * 30)
    print("\n   OpenAgent SDK - Interactive Demo")
    print("   https://github.com/ChrisXHL/openagent-sdk\n")
    print("🚀" * 30)

    # Clean up previous demo data
    import shutil
    for folder in [".agent_demo_1", ".agent_demo_2", ".agent_demo_3",
                   ".agent_demo_4", ".agent_demo_final", ".agent_sessions"]:
        if os.path.exists(folder):
            shutil.rmtree(folder)

    # Run demos
    demo_basic_usage()
    demo_sqlite_storage()
    demo_session_management()
    demo_error_tracking()
    demo_status_report()

    # Final summary
    print("\n" + "=" * 60)
    print("  ✅ Demo Complete!")
    print("=" * 60)
    print("""
Next Steps:
1. Try the Web UI: python web_demo.py
2. Explore the API: python api_demo.py
3. Integrate into your Agent: from openagent import OpenAgentEngine
    """)


if __name__ == "__main__":
    main()
