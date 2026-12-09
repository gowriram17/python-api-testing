import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_delete_booking(booking_id, auth_token):

    response = requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=10
    )

    print("Delete Status:", response.status_code)

    assert response.status_code == 201

    # Verify that the booking no longer exists
    get_response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=10
    )

    assert get_response.status_code == 404