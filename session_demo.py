#!/usr/bin/env python3
"""
Session Management Demo

Demonstrates how to manage multiple sessions/projects
with OpenAgent SDK.
"""

import sys
import shutil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "openagent-sdk"))

from openagent import OpenAgentEngine, EngineConfig, SQLiteStorageWithHistory


class SessionManager:
    """Manage multiple development sessions."""

    def __init__(self, base_workspace: str = "./.sessions"):
        self.base_workspace = base_workspace
        self.sessions = {}

    def create_session(self, name: str, goal: str, phases: list) -> OpenAgentEngine:
        """Create a new session."""
        workspace = f"{self.base_workspace}/{name}"
        storage = SQLiteStorageWithHistory(
            db_path=f"{workspace}/session.db",
            max_history=100
        )
        engine = OpenAgentEngine(config=EngineConfig(workspace=workspace))
        engine.create_plan(goal=goal, phases=phases)
        self.sessions[name] = engine
        return engine

    def get_session(self, name: str) -> OpenAgentEngine:
        """Get an existing session."""
        if name not in self.sessions:
            workspace = f"{self.base_workspace}/{name}"
            self.sessions[name] = OpenAgentEngine(
                config=EngineConfig(workspace=workspace)
            )
        return self.sessions[name]

    def list_sessions(self):
        """List all sessions."""
        return list(self.sessions.keys())

    def generate_report(self) -> str:
        """Generate a report of all sessions."""
        report = ["# Session Report\n"]
        for name, engine in self.sessions.items():
            status = engine.get_status()
            decisions = engine.get_decisions()
            notes = engine.get_notes(section="Progress")

            report.append(f"\n## {name}")
            report.append(f"- Goal: {status['plan']['goal']}")
            report.append(f"- Progress: {status['progress']:.0f}%")
            report.append(f"- Phase: {status.get('current_phase', 'N/A')}")
            report.append(f"- Decisions: {len(decisions)}")
            report.append(f"- Progress Notes: {len(notes)}")

        return "\n".join(report)


def cleanup():
    """Clean up demo data."""
    if Path("./.sessions").exists():
        shutil.rmtree("./.sessions")
    print("🧹 Cleaned up previous session data")


def run_demo():
    """Run the session demo."""
    print("=" * 60)
    print("  Session Management Demo")
    print("=" * 60)

    # Clean up
    cleanup()

    # Create manager
    manager = SessionManager()

    # Create sessions for different features
    print("\n📁 Creating development sessions...")

    # Session 1: Authentication
    auth = manager.create_session(
        name="feature-auth",
        goal="Implement JWT Authentication",
        phases=["Research", "Design", "Implement", "Test"]
    )
    auth.add_decision(
        decision="Use JWT with refresh tokens",
        rationale="Stateless, secure, scalable"
    )
    auth.add_note("Researching OAuth2 flows", section="Research")
    auth.start_phase("Implement")
    print("   ✅ feature-auth: JWT Authentication")

    # Session 2: API
    api = manager.create_session(
        name="feature-api",
        goal="Build REST API",
        phases=["Design", "Implement", "Document", "Test"]
    )
    api.add_decision(
        decision="Use FastAPI",
        rationale="Performance, docs, async"
    )
    api.add_note("Designed 12 endpoints", section="Design")
    api.start_phase("Implement")
    print("   ✅ feature-api: REST API")

    # Session 3: Database
    db = manager.create_session(
        name="feature-db",
        goal="Design Database Schema",
        phases=["Analyze", "Design", "Review"]
    )
    db.add_decision(
        decision="Use PostgreSQL",
        rationale="ACID, JSON, scaling"
    )
    db.add_note("Users, Products, Orders tables", section="Design")
    db.start_phase("Review")
    print("   ✅ feature-db: Database Schema")

    # Session 4: Frontend
    frontend = manager.create_session(
        name="feature-frontend",
        goal="Build React Frontend",
        phases=["Setup", "Components", "Integration", "Testing"]
    )
    frontend.add_decision(
        decision="Use React with TypeScript",
        rationale="Type safety, ecosystem"
    )
    frontend.add_note("Initialized with Vite", section="Setup")
    frontend.start_phase("Components")
    print("   ✅ feature-frontend: React Frontend")

    # Show summary
    print("\n📊 SESSION SUMMARY")
    print("-" * 40)
    for name in manager.list_sessions():
        engine = manager.sessions[name]
        status = engine.get_status()
        print(f"  {name}: {status['progress']:.0f}% - {status.get('current_phase', 'N/A')}")

    # Generate report
    report = manager.generate_report()
    print("\n📄 Generated Report:")
    print("-" * 40)
    print(report)

    # Save report
    with open("session_report.md", "w") as f:
        f.write(report)
    print("\n✅ Report saved to: session_report.md")

    print("\n" + "=" * 60)
    print("  Demo Complete!")
    print("=" * 60)
    print("""
Next steps:
- Run: python web_demo.py  # View in Web UI
- Run: python api_demo.py  # Test REST API
    """)


if __name__ == "__main__":
    run_demo()
