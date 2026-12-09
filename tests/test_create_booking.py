import requests

BASE_URL= "https://restful-booker.herokuapp.com"


def test_create_booking():

    url = f"{BASE_URL}/booking"

    booking_data = {
        "firstname": "Gowri",
        "lastname": "Kumar",
        "totalprice": 500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    response = requests.post(
        url,
        json=booking_data,
        timeout=10
    )

    print("Status code:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200

    response_data = response.json()

    assert "bookingid" in response_data
    assert response_data["booking"]["firstname"] == "Gowri"
    assert response_data["booking"]["lastname"] == "Kumar"
  
