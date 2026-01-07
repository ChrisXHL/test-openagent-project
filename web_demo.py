#!/usr/bin/env python3
"""
Web UI Demo

Launch the Flask web interface for OpenAgent SDK.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "openagent-sdk"))

from openagent.web import run_server

if __name__ == "__main__":
    print("=" * 60)
    print("  OpenAgent SDK - Web UI")
    print("=" * 60)
    print("\n🌐 Starting Web Server...")
    print("   Open: http://localhost:5000")
    print("   Press Ctrl+C to stop\n")

    run_server(host="0.0.0.0", port=5000, workspace="./.agent_web_demo")
