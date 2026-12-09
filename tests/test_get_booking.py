import requests

BASE_URL= "https://restful-booker.herokuapp.com"

def test_get_booking_ids():
    #send GET request
    response= requests.get(f"{BASE_URL}/booking",
    timeout=10
    )

    #verify HTTP status code
    assert response.status_code == 200

    #convert response into JSON
    data = response.json()

    #verify response is a list
    assert isinstance(data, list)

    print("API test passed!")