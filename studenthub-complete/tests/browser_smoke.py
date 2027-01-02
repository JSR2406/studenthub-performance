"""Exercise the public synthetic UI; no account, network, or personal data."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

base = os.environ.get("PREVIEW_URL", "http://127.0.0.1:43129")
screenshots = Path(os.environ.get("SCREENSHOT_DIR", "/tmp/studenthub-ui-screenshots"))
screenshots.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    opts = {"headless": True, "args": ["--no-sandbox"]}
    if os.environ.get("CHROMIUM_EXECUTABLE"):
        opts["executable_path"] = os.environ["CHROMIUM_EXECUTABLE"]
    browser = p.chromium.launch(**opts)
    for label, viewport, reduced in [
        ("desktop", {"width": 1440, "height": 900}, "no-preference"),
        ("mobile", {"width": 390, "height": 844}, "reduce"),
        ("reduced", {"width": 1440, "height": 900}, "reduce"),
    ]:
        context = browser.new_context(viewport=viewport, reduced_motion=reduced)
        page = context.new_page()
        errors, external = [], []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("request", lambda request: external.append(request.url) if not request.url.startswith(base) else None)
        page.goto(base)
        expect(page.get_by_role("heading", name="Make space to learn.")).to_be_visible()
        expect(page.get_by_text("Public synthetic preview", exact=False)).to_be_visible()
        page.keyboard.press("Tab")
        expect(page.get_by_text("Skip to content")).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.locator("#main")).to_be_focused()
        page.evaluate("document.activeElement.blur(); scrollTo(0, 0)")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.screenshot(path=screenshots / f"{label}-home.png", full_page=True, animations="disabled")
        page.get_by_role("link", name="View sample dashboard").click()
        expect(page.get_by_role("heading", name="Sample Dashboard")).to_be_visible()
        expect(page.get_by_text("DEMO-101", exact=True)).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.screenshot(path=screenshots / f"{label}-dashboard.png", full_page=True)
        page.get_by_role("link", name="Browse courses").click()
        expect(page.get_by_role("heading", name="Sample Courses")).to_be_visible()
        query = page.get_by_role("searchbox")
        query.fill("DEMO-101")
        expect(page.get_by_role("status")).to_have_text("1 of 2 sample courses")
        expect(page.get_by_text("DEMO-102 / FICTIONAL")).to_have_count(0)
        query.fill("not-found")
        expect(page.get_by_role("heading", name="No matching examples")).to_be_visible()
        page.get_by_role("button", name="Clear filter", exact=True).last.click()
        expect(page.get_by_role("status")).to_have_text("2 of 2 sample courses")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.screenshot(path=screenshots / f"{label}-courses.png", full_page=True)
        assert not errors, errors
        assert not external, external
        context.close()
        print(f"{label}: home, focus, navigation, catalog filter/empty/reset; no overflow or external requests")
    browser.close()
