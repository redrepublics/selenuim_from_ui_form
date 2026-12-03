# Selenium UI Form Automation

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white](https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge\&logo=selenium\&logoColor=white)" alt="Selenium"/>
&#x20; \<img src="[https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge\&logo=pytest\&logoColor=white)" alt="Pytest"/>
&#x20; \<img src="[https://img.shields.io/badge/Allure_Report-FF6A00?style=for-the-badge&logo=allure&logoColor=white](https://img.shields.io/badge/Allure_Report-FF6A00?style=for-the-badge\&logo=allure\&logoColor=white)" alt="Allure Report"/>
&#x20; \<img src="[https://img.shields.io/badge/Faker-FF6F61?style=for-the-badge](https://img.shields.io/badge/Faker-FF6F61?style=for-the-badge)" alt="Faker"/>
&#x20; \<img src="[https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white](https://img.shields.io/badge/Git-F05032?style=for-the-badge\&logo=git\&logoColor=white)" alt="Git"/>
\</p>

## About the Project

A Python-based UI test automation project for web forms using **Selenium WebDriver** and **Pytest**.

The project focuses on automating user interactions with web forms, validating input data, checking form behavior, and verifying that submitted information is correctly displayed.

Test execution is integrated with **Allure Report** to provide structured test results, readable test steps, and execution reports.

## Application Under Test

The tests are performed against the [QA Guru One Page Form](https://qa-guru.github.io/one-page-form/login.html).

### Login Form

- Authentication form testing.
- Validation of login behavior with different input data.
- Verification of expected page behavior.

### Text Box Form

- Filling in form fields with test data.
- Submitting completed forms.
- Verifying displayed name and email.
- Checking current and permanent address values.
- Testing different input values, including dynamically generated data.
- Validating email input behavior.

## Technology Stack

| Technology         | Purpose                             |
| ------------------ | ----------------------------------- |
| Python             | Programming language                |
| Selenium WebDriver | Browser automation                  |
| Pytest             | Test framework                      |
| Allure Report      | Test reporting and visualization    |
| allure-pytest      | Pytest integration with Allure      |
| Faker              | Dynamic test data generation        |
| Java               | Runtime required by Allure CLI      |
| Git / GitHub       | Version control and project hosting |

## Test Automation Features

### Pytest

- Fixtures for WebDriver initialization and cleanup.
- Shared test configuration using `conftest.py`.
- Test parametrization with `@pytest.mark.parametrize`.
- Reusable test data and element locators.
- Assertions for expected and actual results.
- Automatic browser setup and teardown.

### Selenium WebDriver

- Browser interaction and UI element handling.
- Locating elements by ID and XPath.
- Filling in form fields and submitting forms.
- Retrieving displayed text and validating results.
- Explicit waits using Selenium Expected Conditions.

### Faker

Dynamic test data generation using Faker:

- Names
- Email addresses
- Current addresses
- Permanent addresses

This allows tests to use different input values instead of relying exclusively on hardcoded data.

## Allure Reporting

\<p align="center">   \<a href="[https://allurereport.org/](https://allurereport.org/)">     \<img src="[https://allurereport.org/public/img/allure-report.svg](https://allurereport.org/public/img/allure-report.svg)" alt="Allure Report" width="180"/>   \</a> \</p>

The project uses **Allure Report** to make automated test execution results easier to understand and analyze.

### Implemented Allure Features

- `@allure.feature` — grouping tests by functionality.
- `@allure.story` — describing specific test scenarios.
- `@allure.step()` — dividing test execution into readable steps.
- Parametrized test cases with descriptive IDs.
- Test execution status and detailed result information.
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

`allure-results` stores raw test execution data, while `allure-report` contains the generated HTML report.

Both directories are excluded from Git using `.gitignore`.

## Installation

### Prerequisites

Make sure the following tools are installed:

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

### 5. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 6. Verify Allure installation

```powershell
allure --version
```

The Allure Commandline tool must be installed separately from the Python `allure-pytest` package.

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
│   └── Login form tests
│
├── test_text_box/
│   └── test_one_page_text_box.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Generated Report Directories

Created locally during test execution:

```text
allure-results/    # Raw Allure test results
allure-report/     # Generated HTML report
```

These directories are excluded from version control and are not committed to the repository.

## Author

**Vladislav Zherebyov**

[GitHub Profile](https://github.com/redrepublics)

---

\<p align="center">
&#x20; \<b>Continuous Learning · Test Automation · Quality Assurance\</b>
\</p>
