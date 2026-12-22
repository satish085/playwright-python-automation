from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product to cart
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Initialize checkout page
    checkout_page = CheckoutPage(login_page.page)

    # Start checkout
    checkout_page.start_checkout()

    # Enter customer details
    checkout_page.enter_customer_details(
        "Satish", "Vennapu", "533001"
    )

    # Continue to order overview
    checkout_page.continue_checkout()

    # Finish order
    checkout_page.finish_order()

    # Verify order confirmation
    expect(checkout_page.confirmation_message).to_have_text(
        "Thank you for your order!"
    )