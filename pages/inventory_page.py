
from playwright.sync_api import Page

class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.add_to_cart_button = page.locator(
            "[data-test='add-to-cart-sauce-labs-backpack']"
        )
        self.cart_icon = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")

        # Inventory details
        self.inventory_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")

        # Sort dropdown
        self.sort_dropdown = page.locator(
            "[data-test='product-sort-container']"
        )

    # Add product to cart
    def add_product_to_cart(self):
        self.add_to_cart_button.click()

    # Open cart
    def open_cart(self):
        self.cart_icon.click()

    # Get cart item count
    def get_cart_count(self):
        return self.cart_badge.inner_text()

    # Get total number of products
    def get_product_count(self):
        return self.inventory_items.count()

    # Sort products by price (low to high)
    def sort_by_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    # Sort products by name (A to Z)
    def sort_by_name_a_to_z(self):
        self.sort_dropdown.select_option("az")

    # Get product names
    def get_product_names(self):
        return self.product_names.all_inner_texts()

    # Get product prices
    def get_product_prices(self):
        return self.product_prices.all_inner_texts()
    
   # Add another product to cart
    def add_second_product_to_cart(self):
        self.page.locator(
            "[data-test='add-to-cart-sauce-labs-bike-light']"
        ).click()

    # Add third product to cart
    def add_third_product_to_cart(self):
        self.page.locator(
            "[data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
        ).click()