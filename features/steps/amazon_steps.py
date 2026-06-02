from behave import given, when, then
from pages.amazon_pages import AmazonHomePage, AmazonSearchResultsPage, AmazonProductPage
from utils.logger import get_logger

logger = get_logger(__name__)

@given("I am on the Amazon home page")  # type: ignore
def step_impl(context):
    context.home_page = AmazonHomePage(context.page)
    context.home_page.navigate(context.base_url)

@when('I search for "{product}"')  # type: ignore
def step_impl(context, product):
    context.home_page.search_product(product)

@when("I click on the first product")  # type: ignore
def step_impl(context):
    context.search_results_page = AmazonSearchResultsPage(context.page)
    context.search_results_page.click_first_product()
    
    context.page.wait_for_timeout(2000)
    if len(context.page.context.pages) > 1:
        context.page = context.page.context.pages[-1]
        context.page.bring_to_front()

@when("I add the product to cart")  # type: ignore
def step_impl(context):
    context.product_page = AmazonProductPage(context.page)
    context.product_page.add_to_cart()

@then("I should see the item in the cart")  # type: ignore
def step_impl(context):
    assert context.product_page.verify_added_to_cart(), "Item was not added to the cart."
