from utils.api_utils import APIUtils

def test_get_post():
    base_url = "https://jsonplaceholder.typicode.com"
    response = APIUtils.get(f"{base_url}/posts/1")
    
    assert response.status_code == 200
    assert response.json().get('id') == 1
