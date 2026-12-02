import requests

url = "https://restful-booker.herokuapp.com/booking"
payload = {"firstname":"Susan", "lastname":"Williams",  "totalprice": 12.44, "depositpaid":True,
            "bookingdates" : {
            "checkin" : "2026-12-01",
            "checkout" : "2026-12-22"
            },
            "additionalneeds" : "Breakfast"
            }


response = requests.post(url, json = payload)
body = response.json()
assert response.status_code == 200
assert "bookingid" in body
assert body["booking"]["firstname"] == payload["firstname"]
print(body["bookingid"])