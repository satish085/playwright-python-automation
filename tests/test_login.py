# from playwright.sync_api import expect

# def test_valid_login(login_page):

#     login_page.open()
#     login_page.login("standard_user", "secret_sauce")
#     expect (login_page.page).to_have_url(
#         "https://www.saucedemo.com/inventory.html")

# def test_invalid_login(login_page):

#     login_page.open()
#     login_page.login("invalid_user", "wrong_password")
#     expect(login_page.page.locator("[data-test='error']")
#            ).to_be_visible()

import allure
import pytest
from playwright.sync_api import expect

@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Verify login with valid and invalid credentials")
@allure.description("Verify that users can log in successfully with valid credentials and see an error with invalid credentials.")

@pytest.mark.parametrize("username,password,expected", [
    ("standard_user", "secret_sauce", "success"),
    ("invalid_user", "wrong_password", "error"),
    ("", "", "error"),
    ("locked_out_user", "secret_sauce", "error"),
    ("standard_user", "wrong_password", "error")
])
def test_login(login_page,username,password,expected):

    login_page.open()
    login_page.login(username,password)

    if expected =="success":
        expect(login_page.page).to_have_url(
             "https://www.saucedemo.com/inventory.html"
        )
    else:
        expect(login_page.page.locator("[data-test='error']")
        ).to_be_visible()

# def test_screenshot_demo(login_page):

#     # Open website
#     login_page.open()

#     # Intentionally fail the test
#     assert False, "Testing screenshot capture"