import requests

BASE_URL = "https://restful-booker.herokuapp.com"

# ১. সব বুকিং দেখা (GET)
response = requests.get(BASE_URL + "/booking")

print("=" * 50)
print("📌 1. GET /booking")
print("Status code:", response.status_code)
print("Time:", response.elapsed.total_seconds(), "seconds")
print("Total bookings:", len(response.json()))
print("First 3:", response.json()[:3])

# ২. একটা বুকিং দেখা (GET by ID)
first_id = response.json()[0]["bookingid"]
response = requests.get(BASE_URL + "/booking/" + str(first_id))

print("=" * 50)
print("📌 2. GET /booking/" + str(first_id))
print("Status code:", response.status_code)
data = response.json()
print("Name:", data["firstname"], data["lastname"])
print("Price:", data["totalprice"])
print("Check-in:", data["bookingdates"]["checkin"])

# ৩. ভুল আইডি (Negative)
response = requests.get(BASE_URL + "/booking/99999999")

print("=" * 50)
print("📌 3. GET /booking/99999999")
print("Status code:", response.status_code)
print("Body:", response.text)