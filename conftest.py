
import pytest
import allure
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page):
    return LoginPage(page)


# Capture screenshot when a test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only during test execution failures
    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:
            screenshot = page.screenshot( full_page=True )

            # Attach screenshot to Allure report
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
# command to run all test cases : pytest -v --alluredir=reports/allure-results --clean-alluredir
#                                  allure serve reports/allure-results