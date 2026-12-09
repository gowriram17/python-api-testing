import requests
import pytest
BASE_URL = "https://restful-booker.herokuapp.com"

@pytest.fixture
def booking_id():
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

    # Setup: Create booking
    response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=10
    )

    assert response.status_code == 200

    created_booking_id = response.json()["bookingid"]
    print("Booking created:", created_booking_id)

    yield created_booking_id

    # Teardown: Delete booking only if it still exists
    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=10
    )

    assert auth_response.status_code == 200
    token = auth_response.json()["token"]

    check_response = requests.get(
        f"{BASE_URL}/booking/{created_booking_id}",
        timeout=10
    )

    if check_response.status_code == 200:
        delete_response = requests.delete(
            f"{BASE_URL}/booking/{created_booking_id}",
            headers={"Cookie": f"token={token}"},
            timeout=10
        )

        assert delete_response.status_code == 201
        print("Booking deleted during teardown:", created_booking_id)

    else:
        print("Booking already deleted:", created_booking_id)

@pytest.fixture
def auth_token():

    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=10
    )

    assert auth_response.status_code == 200

    token = auth_response.json()["token"]

    return token

@pytest.fixture
def booking_details(booking_id):
    response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=10
    )

    assert response.status_code == 200

    return response.json()