import pytest
from pages.amazon_pages import AmazonHomePage, AmazonSearchResultsPage, AmazonProductPage
from base.base_pytest import BasePytest
from utils.logger import get_logger

logger = get_logger(__name__)

class TestAmazonAddToCart(BasePytest):

    def test_add_to_cart(self):
        logger.info("Starting test_add_to_cart")
        
        home_page = AmazonHomePage(self.page)
        logger.info(f"Navigating to {self.base_url}")
        home_page.navigate(self.base_url)
        
        logger.info("Searching for 'laptop'")
        home_page.search_product("laptop")
        
        search_results_page = AmazonSearchResultsPage(self.page)
        logger.info("Clicking the first product")
        search_results_page.click_first_product()
        
        self.page.wait_for_timeout(2000)
        if len(self.page.context.pages) > 1:
            self.page = self.page.context.pages[-1]
            self.page.bring_to_front()
        
        product_page = AmazonProductPage(self.page)
        logger.info("Adding product to cart")
        product_page.add_to_cart()
        
        logger.info("Verifying product is in cart")
        assert product_page.verify_added_to_cart(), "Failed to verify that the product was added to the cart"
        logger.info("Test completed successfully")
