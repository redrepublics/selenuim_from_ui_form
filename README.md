# Selenium UI Form Automation

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Allure Report](https://img.shields.io/badge/Allure-Report-orange?style=for-the-badge)
![Faker](https://img.shields.io/badge/Faker-FF6F61?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

## About the Project

A Python-based UI test automation project for web forms using **Selenium WebDriver** and **Pytest**.

The project focuses on automating user interactions with web forms, validating input data, checking form behavior, and verifying that submitted information is correctly displayed.

Test execution is integrated with **Allure Report** to provide structured test results, readable test steps, and HTML reports.

## Application Under Test

[QA Guru One Page Form](https://qa-guru.github.io/one-page-form/login.html)

### Login Form

- Authentication form testing.
- Checking form behavior with different input values.
- Validation of expected application behavior.

### Text Box Form

- Filling in form fields with test data.
- Submitting completed forms.
- Verifying displayed name and email.
- Checking current and permanent address values.
- Testing different input values, including generated data.
- Validating displayed results.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test framework |
| Allure Report | Test reporting and visualization |
| allure-pytest | Pytest integration with Allure |
| Faker | Dynamic test data generation |
| Java | Runtime required by Allure CLI |
| Git / GitHub | Version control |

## Test Automation Features

### Pytest

- Fixtures for WebDriver initialization and cleanup.
- Shared test configuration using `conftest.py`.
- Test parametrization with `@pytest.mark.parametrize`.
- Reusable test data and element locators.
- Assertions for expected and actual results.

### Selenium WebDriver

- Browser interaction and UI element handling.
- Locating elements by ID and XPath.
- Filling in form fields and submitting forms.
- Retrieving displayed text and validating results.
- Explicit waits using Selenium Expected Conditions.

### Faker

Dynamic test data generation:

- Names
- Email addresses
- Current addresses
- Permanent addresses

## Allure Reporting

![Allure Report](https://img.shields.io/badge/Allure-Reporting-orange?style=for-the-badge)

The project uses Allure Report to make automated test execution results easier to analyze.

### Implemented Features

- `@allure.feature` — grouping tests by functionality.
- `@allure.story` — describing test scenarios.
- `@allure.step()` — organizing test execution into readable steps.
- Descriptive parametrized test IDs.
- Test execution statuses and detailed results.
- HTML report generation.

### Allure Report Workflow

**1. Run tests and collect Allure results**

```powershell
pytest --alluredir=allure-results --clean-alluredir
```

**2. Generate and open a temporary report**

```powershell
allure serve allure-results
```

**3. Generate a persistent HTML report**

```powershell
allure generate allure-results --clean -o allure-report
```

**4. Open the generated report**

```powershell
allure open allure-report
```

`allure-results` stores raw test execution data.

`allure-report` contains the generated HTML report.

Both directories are excluded from Git using `.gitignore`.

## Installation

### Prerequisites

- Python
- Google Chrome
- Java
- Allure Commandline

### 1. Clone the repository

```powershell
git clone https://github.com/redrepublics/selenuim_from_ui_form.git
```

### 2. Navigate to the project directory

```powershell
cd selenuim_from_ui_form
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Check Allure installation

```powershell
allure --version
```

**Note:** Allure Commandline must be installed separately from the Python `allure-pytest` package.

## Running Tests

### Run all tests

```powershell
pytest
```

### Run all tests with Allure results

```powershell
pytest --alluredir=allure-results --clean-alluredir
```

### Run Text Box tests

```powershell
pytest test_text_box/test_one_page_text_box.py
```

### Run a specific test

```powershell
pytest test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05
```

### Run tests with detailed console output

```powershell
pytest -v
```

## Project Structure

```text
selenuim_from_ui_form/
│
├── test_login_dir/
│
├── test_text_box/
│   └── test_one_page_text_box.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Generated Report Directories

```text
allure-results/    # Raw Allure test results
allure-report/     # Generated HTML report
```

These directories are generated locally and excluded from version control.

## Author

**Vladislav Zherebyov**

[GitHub Profile](https://github.com/redrepublics)

---

**Continuous Learning · Test Automation · Quality Assurance**