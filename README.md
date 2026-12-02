
# Restful Booker API Automation Testing

## 📌 Project Overview

This project focuses on API automation testing of the **Restful Booker API** using Python, Requests, and Pytest.

The objective is to validate REST API functionality, verify HTTP response codes, validate response data, and test positive and negative scenarios to ensure the API behaves as expected.

API Documentation: https://restful-booker.herokuapp.com/apidoc/index.html

## 🛠️ Tech Stack

- **Python** – Programming language
- **Requests** – For sending HTTP requests and interacting with APIs
- **Pytest** – For test execution and test management
- **Pytest Fixtures** – For reusable setup and authentication token management

## 🧪 Test Coverage

The project covers the following API operations:

### 1. Create Booking (POST)
- Verify successful booking creation.
- Validate response status code.
- Verify booking details in the response.
- Test negative scenarios with invalid or missing data.

### 2. Update Booking (PATCH)
- Verify partial booking updates.
- Validate updated booking details.
- Verify response status codes.
- Test invalid booking IDs and unauthorized requests.

### 3. Delete Booking (DELETE)
- Verify successful booking deletion.
- Validate the delete response.
- Test deletion with invalid booking IDs.
- Verify authorization requirements.

### 4. Authentication
- Generate an authentication token using the API.
- Use a reusable Pytest fixture to manage the authentication token.
- Pass the token in authorized API requests.
- Validate authentication and authorization scenarios.

### 5. Negative Testing
- Invalid request payloads.
- Missing mandatory fields.
- Invalid booking IDs.
- Unauthorized requests.
- Invalid authentication scenarios.
- Unexpected response validation.

## 📂 Project Structure

```text
Restful-Booker-API-Testing/
│
├── tests/
│   ├── test_create_booking.py
│   ├── test_update_booking.py
│   ├── test_delete_booking.py
│   └── test_authentication.py
│
├── conftest.py
├── requirements.txt
├── pytest.ini
└── README.md
```

*Note: The folder and file structure above is a suggested structure. Adjust it according to your actual project.*

## ⚙️ Prerequisites

Make sure the following are installed:

- Python 3.x
- pip (Python package manager)
- Git

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd Restful-Booker-API-Testing
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Tests

Execute all test cases using:

```bash
pytest -v
```

To run a specific test file:

```bash
pytest -v tests/test_create_booking.py
```

To run tests with a detailed execution report:

```bash
pytest -v -s
```

## 📊 Expected Results

The test suite validates:

- API response status codes.
- Response body and JSON data.
- Successful booking creation.
- Partial booking updates.
- Booking deletion.
- Authentication token generation.
- Authorization handling.
- Positive and negative test scenarios.

## 🎯 Project Objective

The main objective of this project is to demonstrate practical knowledge of REST API automation testing using Python and Pytest.

It also demonstrates:

- Writing reusable API automation scripts.
- Managing authentication using Pytest fixtures.
- Validating HTTP methods and responses.
- Implementing positive and negative test cases.
- Organizing test cases using Pytest.
- Executing automated API test suites.

## 👨‍💻 Author

**API Automation Testing Project**

Technologies: Python | Requests | Pytest | REST API Testing
