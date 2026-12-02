import requests

url = "https://restful-booker.herokuapp.com/auth"
payload = {"username": "admin", "password": "password123"}

response = requests.post(url, json=payload)
assert response.status_code == 200
body = response.json()
assert "token" in body
token = body["token"]
print(token)