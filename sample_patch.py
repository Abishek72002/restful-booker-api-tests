import requests
url = "https://restful-booker.herokuapp.com"


# Creating Auth Token
auth_payload = {"username": "admin", "password": "password123"}
auth_response = requests.post(f"{url}/auth", json=auth_payload)
assert auth_response.status_code == 200
auth_body = auth_response.json()
assert "token" in auth_body
auth_token = auth_body["token"]
print(auth_token)


# Creating a new booking
booking_payload = {
    "firstname": "Vedanshi",
    "lastname": "Abishek",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01"
    },
    "additionalneeds": "Snacks"
}
create_response = requests.post(f"{url}/booking", json=booking_payload)
assert create_response.status_code == 200
booking_body = create_response.json()
booking_id = booking_body["bookingid"]
print(booking_id)


# Patch above created Booking
patch_payload = {
    "firstname": "Umaiyal",
    "lastname": "Abishek"
}
patch_headers = {"Cookie": f"token={auth_token}"}
patch_response = requests.patch(f"{url}/booking/{booking_id}", headers=patch_headers, json=patch_payload)
assert patch_response.status_code == 200
patch_body = patch_response.json()
assert patch_body["firstname"] == "Umaiyal"


# Delete user
delete_headers = {"Cookie": f"token={auth_token}"}
delete_response = requests.delete(f"{url}/booking/{booking_id}", headers=delete_headers)
assert delete_response.status_code == 201
assert delete_response.text == "Created"


# Check whether delete or not using get
get_response = requests.get(f"{url}/booking/{booking_id}")
assert get_response.status_code == 404