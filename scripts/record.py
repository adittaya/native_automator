#!/usr/bin/env python3
"""
Interactive element selector recorder.
Usage: python3 scripts/record.py com.whatsapp
"""

import sys
sys.path.insert(0, "..")
from automator import Device

def main():
    pkg = sys.argv[1] if len(sys.argv) > 1 else input("Package: ").strip()
    d = Device(port=8580)

    print(f"\nOpening {pkg}...")
    d.open_app(pkg)
    d.wait(3)

    print("\nCommands:")
    print("  t <text>       click by text")
    print("  i <resourceId> click by ID")
    print("  c <x> <y>      click by coordinates")
    print("  s              screenshot")
    print("  q              quit\n")

    while True:
        cmd = input("> ").strip().split()
        if not cmd:
            continue
        if cmd[0] == "q":
            break
        elif cmd[0] == "t" and len(cmd) >= 2:
            text = " ".join(cmd[1:])
            try:
                d.click_text(text); print("  OK")
            except Exception as e:
                print(f"  FAIL: {e}")
        elif cmd[0] == "i" and len(cmd) >= 2:
            try:
                d.click_id(cmd[1]); print("  OK")
            except Exception as e:
                print(f"  FAIL: {e}")
        elif cmd[0] == "c" and len(cmd) >= 3:
            try:
                d.click_coord(int(cmd[1]), int(cmd[2])); print("  OK")
            except Exception as e:
                print(f"  FAIL: {e}")
        elif cmd[0] == "s":
            d.screenshot(); print("  Screenshot saved")
        else:
            print("  Unknown command")

if __name__ == "__main__":
    main()
