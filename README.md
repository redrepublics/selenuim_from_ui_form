# Selenium UI Test Automation

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-green?logo=selenium)
![Pytest](https://img.shields.io/badge/Pytest-Testing-blue?logo=pytest)
![Allure](https://img.shields.io/badge/Allure-Reports-orange?logo=allure)

A Python-based UI test automation project built with **Selenium WebDriver**, **Pytest**, and **Allure Report**.

The project focuses on automated testing of web forms, with particular attention to authentication scenarios, input validation, and user interaction workflows.

## Project Overview

The tests are designed for the [QA Guru One Page Form](https://qa-guru.github.io/one-page-form/), which provides login and text box forms for practicing UI automation.

The main focus of the project is the authentication test suite located in the [`authentication_tests`](./authentication_tests) directory.

### Authentication Tests

The authentication suite covers the following scenarios:

| Test scenario | Description |
|---|---|
| Successful login | Verify authentication with valid credentials |
| Invalid credentials | Check login behavior with incorrect usernames and passwords |
| Empty fields | Validate required login and password fields |
| Invalid input | Check input values containing whitespace |
| Login and logout | Verify that a user can log in, log out, and log in again |

Parameterized tests are used to validate multiple input combinations without duplicating test code.

### Text Box Tests

The project also includes tests for the Text Box form:

- Filling in name and email fields.
- Entering current and permanent addresses.
- Submitting the form.
- Verifying the displayed output.
- Using dynamically generated test data with Faker.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test framework and test execution |
| Allure Report | Test reporting |
| allure-pytest | Pytest integration with Allure |
| Faker | Dynamic test data generation |
| Git / GitHub | Version control |

## Automation Approach

### Page Object Model

The project uses the Page Object approach to separate page-related logic from test scenarios.

This helps make tests more readable, maintainable, and reusable.

Key elements of the approach:

- **BasePage** — common browser interaction methods.
- **Locators** — centralized element locators.
- **Test data** — reusable test values and expected results.
- **Fixtures** — shared browser setup and page initialization.

### Pytest

The project uses Pytest features to organize and execute tests:

- Fixtures for WebDriver initialization and cleanup.
- Shared configuration through `conftest.py`.
- `@pytest.mark.parametrize` for data-driven testing.
- Reusable test data and locators.
- Assertions for verifying expected application behavior.

### Selenium WebDriver

Selenium is used to:

- Launch and control the browser.
- Locate UI elements using ID and XPath.
- Enter text and interact with buttons.
- Retrieve and verify displayed content.
- Synchronize tests using explicit waits and Expected Conditions.

### Faker

Faker generates dynamic test data for Text Box scenarios, including:

- Names.
- Email addresses.
- Current addresses.
- Permanent addresses.

## Allure Reporting

Allure Report is integrated into the project to provide structured and readable test execution results.

Implemented reporting features include:

- `@allure.feature` — grouping tests by functionality.
- `@allure.story` — describing individual test scenarios.
- `@allure.title` — readable test names.
- `@allure.step` — organizing test execution into steps.
- Descriptive parametrized test IDs.
- Test execution statuses and detailed results.

### Running Allure Reports

Run tests and generate Allure result files:

```bash
pytest --alluredir=allure-results --clean-alluredir
```

Open a temporary report:

```bash
allure serve allure-results
```

Alternatively, generate a persistent HTML report:

```bash
allure generate allure-results --clean -o allure-report
```

Open the generated report:

```bash
allure open allure-report
```

> Allure Commandline requires Java and must be installed separately from the Python `allure-pytest` package.

Generated directories `allure-results/` and `allure-report/` are excluded from version control.

## Installation

### Prerequisites

Make sure the following tools are installed:

- Python 3.x
- Google Chrome
- Java (required for Allure)
- Allure Commandline

### 1. Clone the repository

```bash
git clone https://github.com/redrepublics/selenuim_from_ui_form.git
```

### 2. Navigate to the project directory

```bash
cd selenuim_from_ui_form
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Verify Allure installation

```bash
allure --version
```

## Running Tests

Run the entire test suite:

```bash
pytest
```

Run authentication tests:

```bash
pytest authentication_tests/
```

Run a specific authentication test:

```bash
pytest authentication_tests/test_authentication_tests.py
```

Run Text Box tests:

```bash
pytest test_text_box/
```

Run tests with detailed console output:

```bash
pytest -v
```

Run tests and collect Allure results:

```bash
pytest --alluredir=allure-results --clean-alluredir
```

## Project Structure

```text
selenuim_from_ui_form/
│
├── authentication_tests/
│   └── test_authentication_tests.py
│
├── test_text_box/
│   └── test_one_page_text_box.py
│
├── old_test_login_dir/
│
├── .gitignore
├── README.md
└── requirements.txt
```

The authentication test suite is the primary focus of the project. Additional page-related modules and shared test configuration support reusable browser interactions and test setup.

## Author

**Vladislav Zherebyov**

[GitHub Profile](https://github.com/redrepublics)

---

*Continuous Learning · Test Automation · Quality Assurance*