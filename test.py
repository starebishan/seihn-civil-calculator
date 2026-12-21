"""Run with Python and Playwright, using Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME_PATH"))
    for width in (360, 1200):
        page = browser.new_page(viewport={"width": width, "height": 820})
        page.goto(Path("index.html").resolve().as_uri())
        out = page.locator("output")
        fields = page.locator("#fields input")
        assert out.inner_text() == "0.945 m³", out.inner_text()
        fields.last.fill("5000")
        page.locator(".add").click()
        assert page.locator("#total").inner_text() == "₹4,725"
        for tab, expected in [("Blockwork","171 blocks"),("Steel","31.695 kg"),("Tiles","9 boxes")]:
            page.get_by_text(tab,exact=True).first.click()
            assert out.inner_text().startswith(expected), out.inner_text()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        for unit in ("ft","mm","m"):
            page.select_option("#unit", unit)
            assert out.inner_text() == "9 boxes"
        page.locator("nav button").nth(1).click()
        fields.nth(2).fill("16")
        assert page.locator(".add").is_disabled()
        fields.nth(2).fill("0")
        fields.nth(0).fill("4")
        fields.nth(-2).fill("0")
        assert out.inner_text() == "150 blocks"
        with page.expect_download() as download:
            page.locator("#csv").click()
        assert "4725" in download.value.path().read_text()
        page.locator("#items button").click()
        assert page.locator("#csv").is_disabled()
        page.close()
        print(width, "passed")
    browser.close()
