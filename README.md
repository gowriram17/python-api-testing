# Python API Testing Project

## Project Overview

This project demonstrates automated REST API testing using Python, Pytest, and Requests.

The tests use the Restful Booker API to validate booking operations, API responses, and error handling.

## Technologies Used

- Python
- Pytest
- Requests
- Pytest HTML
- REST API
- Visual Studio Code

## Project Structure

```text
python-api-testing/
├── tests/
│   ├── test_get_booking.py
│   ├── test_invalid_booking.py
│   ├── test_create_booking.py
│   ├── test_update_booking.py
│   ├── test_delete_booking.py
│   ├── test_booking_validation.py
│   └── test_booking_details.py
├── reports/
│   └── reports.html
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Test Scenarios

| Test File | Description |
|---|---|
| test_get_booking.py | Retrieve booking IDs |
| test_invalid_booking.py | Validate invalid booking ID handling |
| test_create_booking.py | Create a new booking |
| test_update_booking.py | Update an existing booking |
| test_delete_booking.py | Delete a booking |
| test_booking_validation.py | Parameterized testing with multiple names |
| test_booking_details.py | Validate booking response data and structure |

## Setup Instructions

1. Clone this repository.
2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the environment on Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run Tests

Run the complete test suite:

```bash
pytest -v -s
```

## Generate HTML Test Report

```bash
pytest -v --html=reports/reports.html --self-contained-html
```

Open `reports/reports.html` in a browser to view the test results.

## API Under Test

[Restful Booker API](https://restful-booker.herokuapp.com)

## Skills Demonstrated

- REST API testing
- HTTP methods: GET, POST, PUT, DELETE
- Positive and negative testing
- Pytest fixtures and fixture dependencies
- Test setup and teardown
- Parameterized testing
- JSON response validation
- HTML test reporting