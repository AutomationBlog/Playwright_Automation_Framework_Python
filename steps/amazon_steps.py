from behave import given, when, then
from pages.amazon_pages import AmazonHomePage, AmazonSearchResultsPage, AmazonProductPage
from utils.logger import get_logger

logger = get_logger(__name__)

@given('I am on the Amazon home page')
def step_given_home(context):
    logger.info("Navigate to Amazon Home Page")
    home_page = AmazonHomePage(context.page)
    home_page.navigate(context.base_url)

@when('I search for "{product_name}"')
def step_when_search(context, product_name):
    logger.info(f"Search for {product_name}")
    home_page = AmazonHomePage(context.page)
    home_page.search_product(product_name)

@when('I click on the first product')
def step_when_click(context):
    logger.info("Click on the first product")
    search_results_page = AmazonSearchResultsPage(context.page)
    search_results_page.click_first_product()

@when('I add the product to cart')
def step_when_add(context):
    logger.info("Add the product to cart")
    product_page = AmazonProductPage(context.page)
    product_page.add_to_cart()

@then('I should see the item in the cart')
def step_then_verify(context):
    logger.info("Verify product in cart")
    product_page = AmazonProductPage(context.page)
    assert product_page.verify_added_to_cart(), "Product was not added to the cart"
