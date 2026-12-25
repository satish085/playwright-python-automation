
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_purchase_with_multiple_products(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add multiple products
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.add_second_product_to_cart()
    inventory_page.open_cart()

    # Verify cart contains two products
    cart_page = CartPage(login_page.page)
    expect(cart_page.cart_item).to_have_count(2)

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Enter customer details
    checkout_page.enter_customer_details("Satish", "Vennapu", "533001")
    checkout_page.continue_checkout()
    checkout_page.finish_order()

    # Verify order confirmation
    expect(checkout_page.confirmation_message).to_have_text(
        "Thank you for your order!"
    )


def test_remove_product_and_complete_purchase(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add multiple products
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.add_second_product_to_cart()
    inventory_page.open_cart()

    # Remove one product
    cart_page = CartPage(login_page.page)
    cart_page.remove_product()

    # Verify one product remains
    expect(cart_page.cart_item).to_have_count(1)

    # Start checkout
    checkout_page = CheckoutPage(login_page.page)
    checkout_page.start_checkout()

    # Enter customer details
    checkout_page.enter_customer_details("Satish", "Vennapu", "533001")
    checkout_page.continue_checkout()
    checkout_page.finish_order()

    # Verify order confirmation
    expect(checkout_page.confirmation_message).to_have_text(
        "Thank you for your order!"
    )
