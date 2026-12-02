import pytest
import requests


@pytest.fixture
def base_url():
    return "https://restful-booker.herokuapp.com"


@pytest.fixture
def auth_token(base_url):
    auth_payload = {
        "username": "admin",
        "password": "password123"
        }
    auth_response = requests.post(f"{base_url}/auth", json=auth_payload)
    assert auth_response.status_code == 200
    auth_body = auth_response.json()
    token = auth_body["token"]
    return token