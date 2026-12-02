import requests


def test_create_booking(base_url):
    booking_payload = {
        "firstname": "Mark",
        "lastname": "Carry",
        "totalprice": 111.22,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Dinner"
    }
    booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
    assert booking_response.status_code == 200, booking_response.text
    booking_body = booking_response.json()
    assert "bookingid" in booking_body
    assert booking_body["booking"]["firstname"] == booking_payload["firstname"]


def test_patch_booking(base_url, auth_token):
    booking_payload = {
        "firstname": "Mark",
        "lastname": "Carry",
        "totalprice": 111.22,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Dinner"
    }
    booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
    assert booking_response.status_code == 200, booking_response.text
    booking_body = booking_response.json()
    assert "bookingid" in booking_body
    assert booking_body["booking"]["firstname"] == booking_payload["firstname"]
    patch_payload = {
        "firstname": "Sam"
    }
    headers = {"Cookie": f"token={auth_token}"}
    booking_id = booking_body["bookingid"]
    patch_response = requests.patch(f"{base_url}/booking/{booking_id}",
                                    headers=headers, json=patch_payload)
    assert patch_response.status_code == 200, patch_response.text
    patch_body = patch_response.json()
    assert patch_body["firstname"] == patch_payload["firstname"] and patch_body["lastname"] == booking_payload["lastname"]


def test_patch_without_token(base_url):
    booking_payload = {
        "firstname": "Mark",
        "lastname": "Carry",
        "totalprice": 111.22,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Dinner"
    }
    booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
    assert booking_response.status_code == 200, booking_response.text
    booking_body = booking_response.json()
    assert "bookingid" in booking_body
    assert booking_body["booking"]["firstname"] == booking_payload["firstname"]
    patch_payload = {
        "firstname": "Sam"
    }
    booking_id = booking_body["bookingid"]
    patch_no_tok_resp = requests.patch(f"{base_url}/booking/{booking_id}", json=patch_payload)
    assert patch_no_tok_resp.status_code == 403


def test_get_booking_wrong_id(base_url):
    get_response = requests.get(f"{base_url}/booking/999399233")
    assert get_response.status_code == 404 , get_response.text


def test_delete_booking(base_url, auth_token):
    booking_payload = {
        "firstname": "Mark",
        "lastname": "Carry",
        "totalprice": 111.22,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2018-01-01",
            "checkout": "2019-01-01"
        },
        "additionalneeds": "Dinner"
    }
    booking_response = requests.post(f"{base_url}/booking", json=booking_payload)
    assert booking_response.status_code == 200, booking_response.text
    booking_body = booking_response.json()
    assert "bookingid" in booking_body
    assert booking_body["booking"]["firstname"] == booking_payload["firstname"]
    booking_id = booking_body["bookingid"]
    headers = {"Cookie": f"token={auth_token}"}
    delete_response = requests.delete(f"{base_url}/booking/{booking_id}", headers=headers)
    assert delete_response.status_code == 201, delete_response.text
    assert delete_response.text == "Created"
    get_response = requests.get(f"{base_url}/booking/{booking_id}")
    assert get_response.status_code == 404