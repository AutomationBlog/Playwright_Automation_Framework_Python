import pytest
import os
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
        "viewport": {
            "width": 1920,
            "height": 1080,
        }
    }

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        logger.error(f"Test failed: {item.name}")
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = os.path.join("reports/screenshots", f"{item.name}.png")
            page.screenshot(path=screenshot_path)
            logger.info(f"Screenshot saved to {screenshot_path}")
