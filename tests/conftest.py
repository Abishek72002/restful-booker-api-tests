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


@pytest.fixture
def booking_payload():
    payload = {
        "firstname": "Jack",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Breakfast"
    }
    return payload


@pytest.fixture
def creating_booking(base_url, booking_payload, auth_token):
    booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
    assert booking_response.status_code == 200
    booking_body = booking_response.json()
    booking_id = booking_body["bookingid"]
    yield booking_id
    headers = {"Cookie": f"token={auth_token}"}
    delete_response = requests.delete(f"{base_url}/booking/{booking_id}", headers=headers)
    assert delete_response.status_code in (201, 404, 405), delete_response.text


# @pytest.fixture
# def creating_booking(base_url, booking_payload, auth_token):
#     booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
#     assert booking_response.status_code == 200
#     booking_id = booking_response.json()["bookingid"]
#     yield booking_id
#     headers = {"Cookie": f"token={auth_token}"}
#     delete_response = requests.delete(f"{base_url}/booking/{booking_id}", headers=headers)
#     assert delete_response.status_code in (201, 404, 405), delete_response.text