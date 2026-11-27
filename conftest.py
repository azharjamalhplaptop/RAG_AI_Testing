"""Shared pytest fixtures and failure evidence for Playwright tests.

The screenshot fixture is optional: it is used only by tests that request
`page`. The current RAG/agent tests are API/application tests and do not need
Playwright screenshots.
"""
from pathlib import Path
import os

import pytest
from playwright.sync_api import sync_playwright

EVIDENCE_DIR = Path("reports/evidence")
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach each test phase report to the test item."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def page(request):
    """Provide a Playwright page and save a screenshot if its test fails."""
    # Set PLAYWRIGHT_HEADLESS=false if you want to watch the browser locally.
    headless = os.getenv("PLAYWRIGHT_HEADLESS", "true").lower() != "false"

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        context = browser.new_context()
        test_page = context.new_page()
        test_page.set_default_timeout(10_000)

        try:
            yield test_page
        finally:
            call_report = getattr(request.node, "rep_call", None)
            if call_report is not None and call_report.failed:
                screenshot_path = EVIDENCE_DIR / f"{request.node.name}.png"
                try:
                    test_page.screenshot(path=str(screenshot_path), full_page=True)
                    print(f"Screenshot saved: {screenshot_path}")
                except Exception as exc:  # Preserve the original test failure.
                    print(f"Could not save screenshot: {exc}")

            context.close()
            browser.close()
