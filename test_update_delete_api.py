import requests

BASE_URL = "https://restful-booker.herokuapp.com"

UPDATED_BOOKING = {
    "firstname": "Updated",
    "lastname": "User",
    "totalprice": 200,
    "depositpaid": False,
    "bookingdates": {
        "checkin": "2027-02-01",
        "checkout": "2027-02-03"
    },
    "additionalneeds": "Dinner"
}


def test_get_token(token):
    assert len(token) > 0


# ---------- PUT (বদলানো) ----------

def test_update_booking(token, booking_id):
    response = requests.put(
        BASE_URL + "/booking/" + str(booking_id),
        json=UPDATED_BOOKING,
        headers={"Cookie": "token=" + token}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["firstname"] == "Updated"
    assert data["totalprice"] == 200


def test_update_booking_without_token(booking_id):
    response = requests.put(
        BASE_URL + "/booking/" + str(booking_id),
        json=UPDATED_BOOKING
    )

    assert response.status_code == 403


# ---------- DELETE (মোছা) ----------

def test_delete_booking(token, booking_id):
    response = requests.delete(
        BASE_URL + "/booking/" + str(booking_id),
        headers={"Cookie": "token=" + token}
    )

    assert response.status_code == 201

    # মোছার পরে খুঁজলে আর পাওয়া যাবে না
    check = requests.get(BASE_URL + "/booking/" + str(booking_id))
    assert check.status_code == 404


def test_delete_booking_without_token(booking_id):
    response = requests.delete(BASE_URL + "/booking/" + str(booking_id))

    assert response.status_code == 403