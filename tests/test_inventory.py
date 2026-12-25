
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage


def test_verify_inventory_products_are_displayed(login_page):
    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Verify product count
    inventory_page = InventoryPage(login_page.page)
    expect(inventory_page.inventory_items).to_have_count(6)


def test_verify_product_names_are_displayed(login_page):
    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Verify product names
    inventory_page = InventoryPage(login_page.page)
    expect(inventory_page.product_names).to_have_count(6)


def test_sort_products_by_price_low_to_high(login_page):
    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Sort products by price
    inventory_page = InventoryPage(login_page.page)
    inventory_page.sort_by_price_low_to_high()

    # Verify products are sorted by price
    prices = inventory_page.get_product_prices()
    numeric_prices = [float(price.replace("$", "")) for price in prices]

    assert numeric_prices == sorted(numeric_prices)


def test_sort_products_by_name_a_to_z(login_page):
    # Login
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Sort products by name
    inventory_page = InventoryPage(login_page.page)
    inventory_page.sort_by_name_a_to_z()

    # Verify products are sorted alphabetically
    names = inventory_page.get_product_names()

    assert names == sorted(names)
