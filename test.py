import requests

# GET individual
response = requests.get("https://restful-booker.herokuapp.com/booking/12")
assert response.status_code == 200
body = response.json()
assert "firstname" in body
assert isinstance(body["totalprice"], int)