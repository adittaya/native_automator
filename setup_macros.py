#!/usr/bin/env python3
"""
Interactive MacroDroid macro setup guide.
Run this — it prints each macro one at a time. Press Enter to advance.
"""

MACROS = [
    ("Click Text", "/click/text", "?q=Hello", [
        "Trigger → Local HTTP Server → URL: /click/text",
        "Action → AutoInput → Click → Find By: Text → Text: [lv=http_q]",
    ]),
    ("Click ID", "/click/id", "?id=com.app:id/btn", [
        "Trigger → Local HTTP Server → URL: /click/id",
        "Action → AutoInput → Click → Find By: ID → ID: [lv=http_id]",
    ]),
    ("Click XPath", "/click/xpath", "?xpath=//Button[@text='Go']", [
        "Trigger → Local HTTP Server → URL: /click/xpath",
        "Action → AutoInput → Click → Find By: XPath → Expression: [lv=http_xpath]",
    ]),
    ("Click Coord", "/click/coord", "?x=500&y=1000", [
        "Trigger → Local HTTP Server → URL: /click/coord",
        "Action → AutoInput → Click → Find By: Coordinates → X: [lv=http_x], Y: [lv=http_y]",
    ]),
    ("Type Text", "/input/text", "?text=hello", [
        "Trigger → Local HTTP Server → URL: /input/text",
        "Action → AutoInput → Input Text → Text: [lv=http_text]",
    ]),
    ("Swipe", "/swipe", "?x1=100&y1=100&x2=200&y2=200&duration=300", [
        "Trigger → Local HTTP Server → URL: /swipe",
        "Action → AutoInput → Swipe → Start X: [lv=http_x1], Start Y: [lv=http_y1]",
        "   End X: [lv=http_x2], End Y: [lv=http_y2], Duration: [lv=http_duration]",
    ]),
    ("Back", "/back", "(none)", [
        "Trigger → Local HTTP Server → URL: /back",
        "Action → AutoInput → System Button → Back",
    ]),
    ("Home", "/home", "(none)", [
        "Trigger → Local HTTP Server → URL: /home",
        "Action → AutoInput → System Button → Home",
    ]),
    ("Recent Apps", "/recent", "(none)", [
        "Trigger → Local HTTP Server → URL: /recent",
        "Action → AutoInput → System Button → Recent Apps",
    ]),
    ("Open App", "/app/open", "?package=com.whatsapp", [
        "Trigger → Local HTTP Server → URL: /app/open",
        "Action → App → Open App → Package: [lv=http_package]",
    ]),
    ("Kill App", "/app/kill", "?package=com.whatsapp", [
        "Trigger → Local HTTP Server → URL: /app/kill",
        "Action → App → Force Stop App → Package: [lv=http_package]",
    ]),
    ("Text Exists", "/text/exists", "?q=Hello&timeout=2", [
        "Trigger → Local HTTP Server → URL: /text/exists",
        "Action → AutoInput → UI Query → Text: [lv=http_q]",
        "Action → MacroDroid → Set Variable → 'found' = true/false",
        "Action → Networking → HTTP Response → {\"found\": true/false}",
    ]),
    ("Screenshot", "/screenshot", "?path=/sdcard/screen.png", [
        "Trigger → Local HTTP Server → URL: /screenshot",
        "Action → MacroDroid → Take Screenshot → Path: [lv=http_path]",
    ]),
    ("Screen On", "/screen/on", "(none)", [
        "Trigger → Local HTTP Server → URL: /screen/on",
        "Action → MacroDroid → Device → Screen On",
    ]),
    ("Screen Off", "/screen/off", "(none)", [
        "Trigger → Local HTTP Server → URL: /screen/off",
        "Action → MacroDroid → Device → Lock Screen",
    ]),
    ("Volume Up", "/volume/up", "(none)", [
        "Trigger → Local HTTP Server → URL: /volume/up",
        "Action → MacroDroid → Volume → Volume Up",
    ]),
    ("Volume Down", "/volume/down", "(none)", [
        "Trigger → Local HTTP Server → URL: /volume/down",
        "Action → MacroDroid → Volume → Volume Down",
    ]),
    ("Notification", "/notification", "?title=Hi&text=Body", [
        "Trigger → Local HTTP Server → URL: /notification",
        "Action → MacroDroid → Notification → Post → Title: [lv=http_title], Text: [lv=http_text]",
    ]),
    ("Clipboard Get", "/clipboard/get", "(none)", [
        "Trigger → Local HTTP Server → URL: /clipboard/get",
        "Action → MacroDroid → Set Variable → 'text' = Clipboard",
        "Action → Networking → HTTP Response → {\"text\": \"...\"}",
    ]),
    ("Clipboard Set", "/clipboard/set", "?text=hello", [
        "Trigger → Local HTTP Server → URL: /clipboard/set",
        "Action → MacroDroid → Clipboard → Set → Text: [lv=http_text]",
    ]),
    ("Locked Check", "/screen/locked", "(none)", [
        "Trigger → Local HTTP Server → URL: /screen/locked",
        "Action → MacroDroid → Set Variable → 'locked' = true/false",
        "Action → Networking → HTTP Response → {\"locked\": true}",
    ]),
]


def main():
    total = len(MACROS)
    print(f"\n  {'='*50}")
    print(f"  native_automator — Macro Setup")
    print(f"  {'='*50}")
    print(f"\n  Create {total} macros in MacroDroid. One at a time.")
    print(f"  Press Enter for each step.\n")
    input("  Start? ")

    for i, (name, ep, params, steps) in enumerate(MACROS, 1):
        sep = "─" * 50
        print(f"\n{sep}")
        print(f"  {i}/{total}: {name}")
        print(f"  Endpoint: {ep}  ({params})")
        print(f"{sep}")
        for s in steps:
            print(f"  {s}")
        print(f"{sep}")
        if i < total:
            input("  [Enter for next] ")
        else:
            input("  [Enter to finish] ")

    print(f"\n  All {total} macros created!")
    print(f"  1. Enable Accessibility for MacroDroid + AutoInput")
    print(f"  2. Enable HTTP Server: MacroDroid → Settings → HTTP Server")
    print(f"  3. Test: python3 scripts/test_connection.py")
    print(f"  4. Automate: python3 scripts/youtube_automation.py")


if __name__ == "__main__":
    main()
