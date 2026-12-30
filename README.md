# Restful Booker API Test Automation

Automated API tests for [Restful Booker](https://restful-booker.herokuapp.com),
a public practice API for booking hotel rooms. Written in **Python** with
**requests** and **pytest**.

## What is tested

| Area   | Test                                                 | Expected result                 |
| ------ | ---------------------------------------------------- | ------------------------------- |
| GET    | Get all bookings                                     | 200, list is not empty          |
| GET    | Get one booking by ID                                | 200, important fields exist     |
| GET    | Get a booking that does not exist                    | 404                             |
| POST   | Create a booking                                     | 200, data matches what was sent |
| POST   | Create a booking, then get it by its new ID          | 200, same name                  |
| POST   | Create a booking with empty data                     | 400 (**known bug**, see below)  |
| Auth   | Get a login token                                    | Token is not empty              |
| PUT    | Update a booking with a token                        | 200, data is updated            |
| PUT    | Update a booking without a token                     | 403                             |
| DELETE | Delete a booking with a token, then check it is gone | 201, then 404                   |
| DELETE | Delete a booking without a token                     | 403                             |

**Total: 11 tests (10 passed, 1 expected failure)**

## Known bug found

When I send an empty request to create a booking, the API returns **500 Internal
Server Error**. It should return **400 Bad Request**, because the problem is the
user's data, not the server.

I did not change the test to make it pass. I marked it with `pytest.mark.xfail`
and wrote the reason, so the bug is visible in every test report.

## Test design decisions

- **Each test creates its own data.** This is a shared public API, and other
  people change or delete bookings. Tests that use my own new booking are not
  flaky.
- **Check fields, not values, for shared data.** For bookings I did not create,
  I only check that the fields exist.
- **Negative and security tests.** I test wrong IDs, empty data, and actions
  without a token.
- **Fixtures in `conftest.py`.** `token` logs in, and `booking_id` creates a
  fresh booking for each test.

## Tech stack

- Python 3
- requests
- pytest
- pytest-html

## Project structure

```
api_testing/
├── conftest.py               # fixtures: token, booking_id
├── test_booking_api.py       # GET and POST tests
├── test_update_delete_api.py # PUT and DELETE tests
├── day44_api.py              # first practice script (print only)
├── pytest.ini
├── requirements.txt
└── report.html               # latest HTML test report
```

## How to run

You need Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

To create an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

## Note

The login used in `conftest.py` (`admin` / `password123`) is the public practice
login from the Restful Booker documentation. In a real project, passwords are
never written in the code.

## Author

**Sabikun Nahar Sithi** · GitHub: [@sithijinia](https://github.com/sithijinia)
