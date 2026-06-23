#!/usr/bin/env bash
set -e
echo "=== native_automator setup ==="
echo ""
echo "No external dependencies needed — uses only Python stdlib."
echo ""
echo "Next:"
echo "  1) python3 setup_macros.py     (create macros in MacroDroid)"
echo "  2) Enable MacroDroid HTTP Server (port 8580)"
echo "  3) python3 scripts/test_connection.py"
echo "  4) python3 scripts/youtube_automation.py"
echo ""
echo "Quick test:"
echo "  python3 -c \"from automator import Device; Device().back()\""
