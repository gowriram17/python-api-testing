import requests

BASE_URL = "https://restful-booker.herokuapp.com"

def test_invalid_booking_id():
    #send GET request with invalid booking ID
    response = requests.get(f"{BASE_URL}/booking/999999",
                            timeout=10
                            )

    #verify HTTP status code
    assert response.status_code == 404

    print("API test for invalid booking ID passed!")