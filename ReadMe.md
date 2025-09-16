Automation Assignment – UI & API Testing
About
This project demonstrates UI & API automation testing using Playwright (Python) + Pytest with the Page Object Model (POM) approach.

Since the original assignment did not provide access to a real application or APIs, the project uses the following public dummy apps:

UI Automation: the-internet.herokuapp.com
Login page → simulates Message Box confirmation

File Upload page → simulates Form with file upload

Inputs page → simulates text field entry

API Automation: reqres.in
POST /api/users → simulates creating a Learning Instance
This setup ensures the project is fully runnable, demonstrates the required automation flows, and follows best practices for test automation.

🛠️ Prerequisites
Python 3.13+

pip (Python package manager)

🚀 Setup Instructions
Clone the repository
git clone https://github.com//automation-assignment.git cd automation-assignment

Create virtual environment
python -m venv venv

Activate virtual environment
venv\Scripts\activate # Windows source venv/bin/activate # Mac/Linux

Install dependencies
pip install -r requirements.txt

Install Playwright browsers
python -m playwright install

📁 Project Structure
automation-assignment/ │ ├── utils/ # API client and helper classes │ └── api_client.py │ ├── tests/ │ ├── api/ # API test cases │ │ └── test_learning_instance.py │ │ │ ├── ui/ # UI test cases │ │ ├── test_form_upload.py │ │ ├── test_message_box_task.py │ │ └── test_input_field.py │ │ │ └── conftest.py # Shared fixtures for UI & API tests │ ├── requirements.txt ├── pytest.ini / pyproject.toml └── README.md

⚡ How to Run Tests
Run all tests (UI + API)
pytest -v

Run only UI tests
pytest tests/ui -v

Run only API tests
pytest tests/api -v

UI tests run headlessly by default (recommended for CI/CD)
To run with browser GUI for debugging:
HEADLESS=false pytest tests/ui -v

Optional: Check code coverage for API utils
pytest --cov=utils tests/api -v

x📝 Notes / Best Practices
UI Tests: Use Playwright’s headless browser by default.

API Tests: Use mocked API responses; no real API key required.

Fixtures: Defined in conftest.py for reusable browser, page, and API contexts.

Page Object Model (POM): Helps maintain clear separation between test logic and page interactions.

✨ How to Add New Tests
UI Tests
Create a new Python file in tests/ui/.

Use the page fixture from conftest.py.

Example:

def test_example_ui(page): page.goto("https://the-internet.herokuapp.com/inputs") page.fill("input[type='number']", "42") assert page.input_value("input[type='number']") == "42"

API Tests
Create a new Python file in tests/api/.

Use the request_ctx fixture from conftest.py.

Example:

from utils.api_client import APIClient

def test_example_api(request_ctx): client = APIClient(request_ctx) response = client.create_user({"name": "Neo", "job": "Tester"}) assert "id" in response

Mocking Responses (Optional)
You can override request_ctx.post or request_ctx.get using MagicMock for testing different API scenarios.

🔗 References
Playwright Python Docs

Pytest Docs

Reqres.in API

The Internet Herokuapp