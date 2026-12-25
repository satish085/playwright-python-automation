from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_verify_product_details(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Verify product name and price
    cart_page = CartPage(login_page.page)

    expect(cart_page.product_name).to_have_text("Sauce Labs Backpack")
    expect(cart_page.product_price).to_have_text("$29.99")


def test_remove_product_from_cart(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    # Remove product
    cart_page = CartPage(login_page.page)
    cart_page.remove_product()

    # Verify cart is empty
    expect(cart_page.cart_item).to_have_count(0)


def test_cart_item_count(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add product
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()

    # Verify cart count
    expect(inventory_page.cart_badge).to_have_text("1")

def test_add_multiple_products_to_cart(login_page):

    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Add multiple products
    inventory_page = InventoryPage(login_page.page)
    inventory_page.add_product_to_cart()
    inventory_page.add_second_product_to_cart()
    inventory_page.add_third_product_to_cart()

    # Verify cart count
    expect(inventory_page.cart_badge).to_have_text("3")