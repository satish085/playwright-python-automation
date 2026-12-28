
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

             # Save screenshot in screenshots folder
            import os
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = f"screenshots/{item.name}.png"
            with open(screenshot_path, "wb") as file:
                file.write(screenshot)

            # Attach screenshot to Allure report
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )













# command to run all test cases and view html report on local:
# allure generate reports/allure-results --clean -o reports/allure-report
# cd reports/allure-report
# python3 -m http.server 8000

#To view html report from jenkins
#download, extract 
#python3 -m http.server 8000
#http://localhost:8000 


#To run jenkins 
# sudo systemctl start jenkins
# sudo systemctl status jenkins

#To automate build when code is pushed 
#Your GitHub webhook depends on the ngrok tunnel being active.
# ngrok http 8080

