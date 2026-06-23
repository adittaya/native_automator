#!/usr/bin/env python3
"""YouTube automation example."""

import sys
sys.path.insert(0, "..")
from automator import Device

d = Device(port=8580)

d.open_app("com.google.android.youtube")
d.wait(5)
d.click_id("com.google.android.youtube:id/search_icon")
d.wait(1)
d.type_text("python automation")
d.wait(2)
d.scroll_down()
d.wait(1)
d.click_id("com.google.android.youtube:id/title")
d.wait(5)
d.click_id("com.google.android.youtube:id/like_button")
print("Done.")
