import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def token():
    # Restful Booker-এর পাবলিক প্র্যাকটিস লগইন (ডকুমেন্টেশনে দেওয়া)
    login_data = {"username": "admin", "password": "password123"}
    response = requests.post(BASE_URL + "/auth", json=login_data)
    return response.json()["token"]


@pytest.fixture
def booking_id():
    # প্রতিটা টেস্টের জন্য নতুন একটা বুকিং তৈরি
    new_booking = {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-12"
        },
        "additionalneeds": "Breakfast"
    }
    response = requests.post(BASE_URL + "/booking", json=new_booking)
    return response.json()["bookingid"]