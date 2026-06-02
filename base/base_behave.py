import os
from utils.json_utils import load_json_file
from utils.logger import get_logger
from playwright.sync_api import sync_playwright

logger = get_logger(__name__)

class BaseBehave:
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "config", "config.json"))
    config = load_json_file(config_path)

    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.config.get("headless", True))
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.base_url = self.config.get("base_url")

    def close(self):
        self.page.close()
        self.context.close()
        self.browser.close()
        self.playwright.stop()
