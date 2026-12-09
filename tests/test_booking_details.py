def test_get_booking_details(booking_details):
    # Verify actual booking values
    assert booking_details["firstname"] == "Gowri"
    assert booking_details["lastname"] == "Kumar"
    assert booking_details["totalprice"] == 500
    assert booking_details["depositpaid"] is True
    # Verify response structure
    assert isinstance(booking_details, dict)

    assert "firstname" in booking_details
    assert "lastname" in booking_details
    assert "totalprice" in booking_details
    assert "depositpaid" in booking_details
    assert "bookingdates" in booking_details
     # Verify data types
    assert isinstance(booking_details["firstname"], str)
    assert isinstance(booking_details["totalprice"], int)
    assert isinstance(booking_details["depositpaid"], bool)
    assert isinstance(booking_details["bookingdates"], dict)
    print("Booking details verified successfully!")


