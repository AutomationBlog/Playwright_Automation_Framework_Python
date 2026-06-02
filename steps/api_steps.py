from behave import given, then
from utils.api_utils import APIUtils

@given('I make a GET request to "{endpoint}"')
def step_given_request(context, endpoint):
    base_url = "https://jsonplaceholder.typicode.com"
    context.response = APIUtils.get(base_url + endpoint)

@then('the response status should be {status:d}')
def step_then_status(context, status):
    assert context.response.status_code == status, f"Expected {status}, got {context.response.status_code}"

@then('the response should contain id {expected_id:d}')
def step_then_verify_id(context, expected_id):
    data = context.response.json()
    assert data.get('id') == expected_id, f"Expected id {expected_id}, got {data.get('id')}"
