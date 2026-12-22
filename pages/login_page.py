import allure
from playwright.sync_api import Page

class LoginPage:

     #constructor
    def __init__(self,page:Page):
       self.page=page

       #locators
       self.username=page.get_by_placeholder("Username")
       self.password=page.get_by_placeholder("Password")
       self.login_button=page.get_by_role("button",name="Login")

     #open  
    @allure.step("Open SauceDemo website")
    def open(self):
        self.page.goto("https://www.saucedemo.com/")

     #login
    @allure.step("Login with username: {username}")
    def login(self,username,password):

        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()