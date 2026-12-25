# Playwright Python Automation Framework

## Overview
A web automation framework built using Python, Playwright and Pytest, following the Page Object Model (POM) design pattern.

## Tech Stack
- Python
- Playwright
- Pytest
- Allure Reports

## Project Coverage
- **Login:** Valid and invalid login scenarios.
- **Cart:** Add products, verify product details, remove products and validate cart count.
- **Checkout:** Complete the checkout process and verify order confirmation.

## Framework Features
- Page Object Model (POM)
- Reusable Pytest fixtures
- Data-driven testing using parametrization
- Automatic screenshot capture on test failure
- Allure reporting with test steps, descriptions and severity

## Project Structure
```text
pages/          - Page classes and locators
tests/          - Test cases
reports/        - Allure results and reports
screenshots/    - Failure screenshots
conftest.py     - Fixtures and Pytest hooks
pytest.ini      - Pytest configuration
requirements.txt - Project dependencies
.gitignore      - Git ignored files
```

## Setup

Clone the repository:

```bash
git clone https://github.com/satish085/playwright-python-automation.git
cd playwright-python-automation
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Run Tests

```bash
pytest
```

## Generate Allure Report

```bash
pytest --alluredir=reports/allure-results --clean-alluredir
allure serve reports/allure-results
```
# CI/CD workflow test
Jenkins CI integration configured with GitHub webhook.
