import copy
import json
import os
import urllib.parse

import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

LT_USERNAME = os.getenv("LT_USERNAME", "")
LT_ACCESS_KEY = os.getenv("LT_ACCESS_KEY", "")
LT_GRID_URL = os.getenv("LT_GRID_URL", "wss://cdp.lambdatest.com/playwright")
USE_REMOTE = os.getenv("USE_REMOTE", "true").lower() == "true"

BROWSERS = [
    {
        "id": "win10-chrome",
        "pw_browser": "chromium",
        "caps": {
            "browserName": "Chrome",
            "browserVersion": "latest",
            "LT:Options": {
                "platform": "Windows 10",
                "build": "Playwright 101 Assignment",
                "network": True,
                "video": True,
                "console": True,
                "screenshot": True,
            },
        },
    },
    {
        "id": "mac-firefox",
        "pw_browser": "firefox",
        "caps": {
            "browserName": "pw-firefox",
            "browserVersion": "latest",
            "LT:Options": {
                "platform": "macOS Catalina",
                "build": "Playwright 101 Assignment",
                "network": True,
                "video": True,
                "console": True,
                "screenshot": True,
            },
        },
    },
]


@pytest.fixture(params=BROWSERS, ids=[b["id"] for b in BROWSERS])
def page(request):
    env = request.param
    pw = sync_playwright().start()

    if USE_REMOTE and LT_USERNAME and LT_ACCESS_KEY:
        caps = copy.deepcopy(env["caps"])
        caps["LT:Options"]["user"] = LT_USERNAME
        caps["LT:Options"]["accessKey"] = LT_ACCESS_KEY
        caps["LT:Options"]["name"] = request.node.name
        ws = f"{LT_GRID_URL}?capabilities={urllib.parse.quote(json.dumps(caps))}"
        browser = getattr(pw, env["pw_browser"]).connect(ws)
        # For remote sessions skip new_context() — the cloud server's BrowserContext
        # initializer is missing fields that Playwright 1.58 expects, causing a
        # KeyError on creation. new_page() uses the implicit default context instead.
        pg = browser.new_page(viewport={"width": 1920, "height": 1080})
        try:
            yield pg
        finally:
            # browser.close() closes all pages/sessions on the remote end;
            # calling pg.close() first can crash when the cloud server sends
            # a BrowserContext initializer that the local Playwright can't parse
            try:
                browser.close()
            except Exception:
                pass
            pw.stop()
    else:
        browser = getattr(pw, env["pw_browser"]).launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        pg = context.new_page()
        try:
            yield pg
        finally:
            pg.close()
            context.close()
            browser.close()
            pw.stop()
