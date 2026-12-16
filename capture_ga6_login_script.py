# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright"]
# ///

import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

# Replace with your actual GA6 assignment page URL before running
GA6_URL = "PASTE_YOUR_GA6_URL_HERE"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(GA6_URL)
    input(
        "Log into GA6 in the browser window, confirm Question 2 is visible, "
        "then press Enter here..."
    )
    context.storage_state(path="storage_state.json")
    browser.close()

b64 = base64.b64encode(Path("storage_state.json").read_bytes()).decode("ascii")
Path("storage_state.b64.txt").write_text(b64, encoding="utf-8")
print(
    "Done! Open storage_state.b64.txt and paste its contents into "
    "GitHub Secret GA6_STORAGE_STATE, then delete both local files."
)
