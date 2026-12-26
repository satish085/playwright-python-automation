# AI-Assisted Automation Documentation

## 1. Overview

AI tools were used as assistants during the development of this Playwright Python automation framework. AI helped with test scenario generation, code suggestions, debugging, and framework improvements.

All suggested code was reviewed, understood, executed, and validated before being included in the project.

## 2. AI-Assisted Test Case Generation

AI was used to identify test scenarios for the SauceDemo application.

Examples:

- Login with valid credentials.
- Login with invalid credentials.
- Login with empty credentials.
- Verify product details.
- Verify product sorting.
- Add and remove products from the cart.
- Validate checkout form fields.
- Complete an end-to-end purchase.

AI helped identify positive, negative, and end-to-end testing scenarios.

## 3. AI-Assisted Debugging

### Issue: Playwright Strict Mode Violation

**Problem:**

When multiple products were added to the cart, Playwright reported a strict-mode violation because the locator matched multiple Remove buttons.

**AI-assisted solution:**

The locator was updated to:

```python
def remove_product(self):
    self.remove_button.first.click()
```

**Result:**

The automation successfully removed the first product, and the end-to-end test passed.

## 4. AI-Assisted Screenshot Capture

AI helped implement failure screenshot capture using the Pytest `pytest_runtest_makereport` hook.

The implementation:

- Detects test execution failures.
- Captures a full-page screenshot.
- Saves the screenshot in the `screenshots/` directory.
- Attaches the screenshot to the Allure report.

**Result:**

Screenshot capture was verified using an intentionally failing test. The screenshot was successfully included in the Allure results and made available through Jenkins artifacts.

## 5. Code Review and Validation

AI suggestions were not blindly accepted.

The development process included:

1. Reviewing the suggested code.
2. Understanding the implementation.
3. Integrating it into the framework.
4. Executing tests using Pytest.
5. Checking test results and debugging failures.
6. Verifying the Allure reports and screenshots.

## 6. Tools Used

- ChatGPT – Test scenario generation, code assistance, debugging, and explanations.
- Python – Programming language.
- Playwright – Browser automation.
- Pytest – Test execution and fixtures.
- Allure – Test reporting.
- GitHub – Source code management.
- Jenkins – CI/CD pipeline.

## 7. Conclusion

AI was used as a development and debugging assistant throughout the automation project. The final implementation was reviewed and validated through actual test execution.

AI-assisted development helped improve productivity, understand automation issues, and build a reusable automation framework.