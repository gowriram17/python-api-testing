
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_update_booking(booking_id, auth_token):

    updated_data = {
        "firstname": "Gowri",
        "lastname": "Kumar",
        "totalprice": 750,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast and Dinner"
    }

    update_response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated_data,
        headers={
            "Cookie": f"token={auth_token}",
            "Content-Type": "application/json"
        },
        timeout=10
    )

    print("Update Status:", update_response.status_code)
    print("Updated Response:", update_response.json())

    assert update_response.status_code == 200

    updated_booking = update_response.json()

    assert updated_booking["totalprice"] == 750
    assert updated_booking["additionalneeds"] == "Breakfast and Dinner"
