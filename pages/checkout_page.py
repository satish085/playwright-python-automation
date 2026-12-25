
from playwright.sync_api import Page

class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.checkout_button = page.get_by_role("button", name="Checkout")
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.postal_code = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.finish_button = page.get_by_role("button", name="Finish")
        self.confirmation_message = page.locator(".complete-header")

        # Error and order overview
        self.error_message = page.locator("[data-test='error']")
        self.overview_items = page.locator(".cart_item")

    # Click checkout button
    def start_checkout(self):
        self.checkout_button.click()

    # Enter customer details
    def enter_customer_details(self, first_name, last_name, postal_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    # Continue to order overview
    def continue_checkout(self):
        self.continue_button.click()

    # Finish the order
    def finish_order(self):
        self.finish_button.click()

    # Get checkout error message
    def get_error_message(self):
        return self.error_message.inner_text()

    # Get number of products in order overview
    def get_overview_item_count(self):
        return self.overview_items.count()
