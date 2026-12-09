import requests
import pytest

BASE_URL = "https://restful-booker.herokuapp.com"

@pytest.mark.parametrize("firstname", ["Gowri", "John", "Priya"])
def test_create_booking_with_different_names(firstname):

    booking_data = {
        "firstname": firstname,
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
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["booking"]["firstname"] == firstname