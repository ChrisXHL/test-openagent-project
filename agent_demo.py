#!/usr/bin/env python3
"""
AI Agent Workflow Demo

Demonstrates how an AI Agent would use OpenAgent SDK
to track progress and decisions during development.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "openagent-sdk"))

from openagent import OpenAgentEngine, EngineConfig


class CodingAgent:
    """Example AI Agent that uses OpenAgent SDK."""

    def __init__(self, project_name: str):
        self.engine = OpenAgentEngine(
            config=EngineConfig(workspace=f"./.agent_{project_name}")
        )
        self.project_name = project_name
        print(f"🤖 Agent initialized for: {project_name}")

    def start_task(self, task_description: str, phases: list):
        """Start a new development task."""
        self.engine.create_plan(goal=task_description, phases=phases)
        print(f"✅ Started: {task_description}")

    def make_decision(self, decision: str, rationale: str):
        """Record an architectural or design decision."""
        self.engine.add_decision(decision=decision, rationale=rationale)
        print(f"📝 Decision: {decision}")

    def log_progress(self, message: str, section: str = "Progress"):
        """Log progress update."""
        self.engine.add_note(message, section=section)
        print(f"📌 Note ({section}): {message}")

    def start_phase(self, phase_name: str):
        """Start a new phase."""
        self.engine.start_phase(phase_name)
        print(f"▶️  Started phase: {phase_name}")

    def complete_phase(self, phase_name: str):
        """Complete current phase."""
        self.engine.complete_phase(phase_name)
        print(f"✅ Completed phase: {phase_name}")

    def log_error(self, error: str, resolution: str):
        """Log an error and its resolution."""
        self.engine.log_error(error=error, resolution=resolution)
        print(f"❌ Error: {error}")
        print(f"   → Resolution: {resolution}")

    def get_summary(self) -> dict:
        """Get current progress summary."""
        return self.engine.get_status()

    def print_status(self):
        """Print current status."""
        status = self.engine.get_status()
        print(f"\n📊 STATUS for {self.project_name}")
        print(f"   Goal: {status['plan']['goal']}")
        print(f"   Progress: {status['progress']:.0f}%")
        print(f"   Current Phase: {status.get('current_phase', 'N/A')}")
        print(f"   Decisions: {status['decisions_count']}")
        print(f"   Notes: {status['notes_count']}")
        print(f"   Errors: {status['errors_count']}")


def run_demo():
    """Run the agent demo."""
    print("=" * 60)
    print("  AI Agent Workflow Demo")
    print("=" * 60)

    # Create agent
    agent = CodingAgent("web-api-project")

    # Start task
    agent.start_task(
        task_description="Build REST API for E-commerce Platform",
        phases=[
            "Database Design",
            "API Design",
            "User Endpoints",
            "Product Endpoints",
            "Order Endpoints",
            "Authentication",
            "Testing",
            "Documentation"
        ]
    )

    # Phase 1: Database Design
    agent.start_phase("Database Design")
    agent.make_decision(
        decision="Use PostgreSQL as primary database",
        rationale="ACID compliance, JSON support, excellent for relational data"
    )
    agent.make_decision(
        decision="Use SQLAlchemy ORM",
        rationale="Pythonic, type hints support, flexible querying"
    )
    agent.log_progress("Schema: users, products, orders, categories", "Database")
    agent.complete_phase("Database Design")

    # Phase 2: API Design
    agent.start_phase("API Design")
    agent.make_decision(
        decision="Use RESTful conventions",
        rationale="Industry standard, easy to understand, good tooling"
    )
    agent.make_decision(
        decision="Use FastAPI framework",
        rationale="High performance, automatic docs, native async support"
    )
    agent.log_progress("Endpoints: /api/v1/users, /api/v1/products, /api/v1/orders", "API")
    agent.complete_phase("API Design")

    # Phase 3: User Endpoints
    agent.start_phase("User Endpoints")
    agent.log_progress("Created CRUD endpoints for users", "Implementation")
    agent.log_progress("Added email validation", "Implementation")
    agent.complete_phase("User Endpoints")

    # Phase 4: Product Endpoints
    agent.start_phase("Product Endpoints")
    agent.log_progress("Created product CRUD", "Implementation")
    agent.make_decision(
        decision="Add image upload to S3",
        rationale="Scalable, cost-effective, CDN integration"
    )
    agent.complete_phase("Product Endpoints")

    # Phase 5: Order Endpoints
    agent.start_phase("Order Endpoints")
    agent.log_error(
        error="Race condition in inventory check",
        resolution="Added pessimistic locking on inventory table"
    )
    agent.log_progress("Created order processing workflow", "Implementation")
    agent.complete_phase("Order Endpoints")

    # Phase 6: Authentication
    agent.start_phase("Authentication")
    agent.make_decision(
        decision="Use JWT tokens with refresh token rotation",
        rationale="Stateless, secure, easy to scale"
    )
    agent.log_progress("Implemented OAuth2 password flow", "Security")
    agent.log_progress("Added rate limiting", "Security")
    agent.complete_phase("Authentication")

    # Show final status
    agent.print_status()

    # Print decisions
    print(f"\n📋 ARCHITECTURAL DECISIONS ({agent.engine.get_decisions().__len__()} total):")
    for d in agent.engine.get_decisions():
        print(f"   • {d['decision']}")
        print(f"     {d['rationale'][:80]}...")

    print("\n" + "=" * 60)
    print("  Demo Complete! Run: python web_demo.py for Web UI")
    print("=" * 60)


if __name__ == "__main__":
    run_demo()
