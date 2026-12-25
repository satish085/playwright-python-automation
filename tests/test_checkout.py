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


def test_checkout_without_customer_details(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Continue without entering details
    checkout_page.continue_checkout()

    # Verify error message
    expect(checkout_page.error_message).to_have_text(
        "Error: First Name is required"
    )


def test_checkout_without_last_name(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Enter details without last name
    checkout_page.enter_customer_details("Satish", "", "533001")
    checkout_page.continue_checkout()

    # Verify error message
    expect(checkout_page.error_message).to_have_text(
        "Error: Last Name is required"
    )


def test_checkout_without_postal_code(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Enter details without postal code
    checkout_page.enter_customer_details("Satish", "Vennapu", "")
    checkout_page.continue_checkout()

    # Verify error message
    expect(checkout_page.error_message).to_have_text(
        "Error: Postal Code is required"
    )


def test_verify_order_overview_contains_product(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Enter customer details
    checkout_page.enter_customer_details("Satish", "Vennapu", "533001")
    checkout_page.continue_checkout()

    # Verify product in order overview
    expect(checkout_page.overview_items).to_have_count(1)
