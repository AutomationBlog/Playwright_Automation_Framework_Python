from behave import given, then
from utils.api_utils import APIUtils

base_url = "https://jsonplaceholder.typicode.com"

@given('I make a GET request to "{endpoint}"')  # type: ignore
def step_impl(context, endpoint):
    context.response = APIUtils.get(f"{base_url}{endpoint}")

@then('the response status should be {status_code:d}')  # type: ignore
def step_impl(context, status_code):
    assert context.response.status_code == status_code, f"Expected status {status_code}, got {context.response.status_code}"

@then('the response should contain id {item_id:d}')  # type: ignore
def step_impl(context, item_id):
    assert context.response.json().get('id') == item_id, f"Expected id {item_id}, got {context.response.json().get('id')}"
