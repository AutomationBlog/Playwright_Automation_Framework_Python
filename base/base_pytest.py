import pytest
import os
from utils.json_utils import load_json_file
from utils.logger import get_logger

logger = get_logger(__name__)

class BasePytest:
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "config", "config.json"))
    config = load_json_file(config_path)

    @pytest.fixture(autouse=True)
    def setup_base(self, page):
        self.page = page
        self.base_url = self.config.get("base_url", "https://www.amazon.com")
        logger.info(f"Initialized BasePytest with URL: {self.base_url}")
