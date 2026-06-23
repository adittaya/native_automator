# native_automator

**Android native UI automation from Termux — no root, no ADB, no laptop.**

Uses MacroDroid HTTP Server + AutoInput plugin to control any app via
AccessibilityService. Your Python scripts call Selenium-like methods
(`click_text`, `click_id`, `swipe`, etc.) via HTTP to localhost.

## Quick Start

1. Install [MacroDroid](https://play.google.com/store/apps/details?id=com.arlosoft.macrodroid) + [AutoInput](https://play.google.com/store/apps/details?id=com.joaomgcd.autoinput)
2. Enable Accessibility for both apps (Settings → Accessibility)
3. Enable MacroDroid HTTP Server (Settings → HTTP Server → port 8580)
4. **`python3 setup_macros.py`** — interactive macro creation guide
5. **`python3 scripts/test_connection.py`** — verify macros work

```python
from automator import Device

d = Device()
d.open_app("com.whatsapp")
d.click_text("Search")
d.type_text("Hello")
d.click_id("com.whatsapp:id/send")
d.back()
```

## API

| Method | Description |
|--------|-------------|
| `click_text("Login")` | Click by visible text |
| `click_id("com.app:id/btn")` | Click by Android resource ID |
| `click_xpath("//Button")` | Click by XPath |
| `click_coord(500, 1000)` | Tap at coordinates |
| `type_text("hello")` | Type into focused element |
| `swipe(x1,y1,x2,y2,d)` | Swipe gesture |
| `scroll_down()` / `scroll_up()` | Scroll one screen |
| `back()` / `home()` / `recent_apps()` | System navigation |
| `open_app("com.whatsapp")` | Launch an app |
| `wait_for_text("Done", 15)` | Wait for text to appear |
| `screenshot()` | Capture screen |
| `text_exists("Hello")` | Check if text is visible |

## Files

```
automator/          → Python package (Device, By, Gestures)
scripts/            → Example automations + recorder
setup_macros.py     → Interactive MacroDroid setup guide
```

Run `python3 setup_macros.py` and follow along to create the macros.
