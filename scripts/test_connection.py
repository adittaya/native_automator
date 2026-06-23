#!/usr/bin/env python3
"""Test MacroDroid HTTP connection and list available macros."""

import sys, urllib.request

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = sys.argv[2] if len(sys.argv) > 2 else "8580"

print(f"Testing MacroDroid HTTP server at {HOST}:{PORT}...")
try:
    r = urllib.request.urlopen(f"http://{HOST}:{PORT}/", timeout=5)
    print(f"  [OK] Server reachable (HTTP {r.getcode()})")
except urllib.error.URLError as e:
    print(f"  [FAIL] Cannot connect: {e.reason}")
    print("  → Enable HTTP Server in MacroDroid Settings")
    sys.exit(1)

ENDPOINTS = [
    "/click/text?q=test", "/click/id?id=test", "/back", "/home",
    "/app/open?package=com.android.settings",
    "/swipe?x1=100&y1=100&x2=200&y2=200", "/input/text?text=hello",
]
print("\nTesting macros:")
for ep in ENDPOINTS:
    path = ep.split("?")[0]
    try:
        r = urllib.request.urlopen(f"http://{HOST}:{PORT}{ep}", timeout=3)
        print(f"  [{r.getcode()}] {path}")
    except urllib.error.HTTPError as e:
        icon = "   CREATE" if e.code == 404 else "?"
        print(f"  [{e.code}]{icon} {path}")
    except Exception as e:
        print(f"  [!] {path}: {e}")

print("\nDone.")
