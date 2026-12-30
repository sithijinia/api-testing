import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"

NEW_BOOKING = {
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


# ---------- GET টেস্ট (দিন ১৫) ----------

def test_get_all_bookings():
    response = requests.get(BASE_URL + "/booking")

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_one_booking():
    all_bookings = requests.get(BASE_URL + "/booking").json()
    first_id = all_bookings[0]["bookingid"]

    response = requests.get(BASE_URL + "/booking/" + str(first_id))

    assert response.status_code == 200
    data = response.json()
    assert "firstname" in data
    assert "lastname" in data
    assert "bookingdates" in data


def test_get_booking_not_found():
    response = requests.get(BASE_URL + "/booking/99999999")

    assert response.status_code == 404


# ---------- POST টেস্ট (দিন ১৬) ----------

def test_create_booking():
    response = requests.post(BASE_URL + "/booking", json=NEW_BOOKING)

    assert response.status_code == 200
    data = response.json()
    assert "bookingid" in data
    assert data["booking"]["firstname"] == "Test"
    assert data["booking"]["totalprice"] == 150


def test_create_and_get_booking():
    # ১. তৈরি করা
    create_response = requests.post(BASE_URL + "/booking", json=NEW_BOOKING)
    booking_id = create_response.json()["bookingid"]

    # ২. সেই আইডি দিয়ে খোঁজা
    response = requests.get(BASE_URL + "/booking/" + str(booking_id))

    assert response.status_code == 200
    data = response.json()
    assert data["firstname"] == "Test"
    assert data["lastname"] == "User"


@pytest.mark.xfail(reason="Known bug: API returns 500 instead of 400 for empty data")
def test_create_booking_with_empty_data():
    response = requests.post(BASE_URL + "/booking", json={})

    # ভালো API ভুল ডেটা পেলে 400 (Bad Request) দেয়
    assert response.status_code == 400