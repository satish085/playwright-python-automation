from playwright.sync_api import Page

class InventoryPage:

    def __init__(self,page:Page):
        self.page=page

        #locators
        self.add_to_cart_button=page.locator(
            "[data-test='add-to-cart-sauce-labs-backpack']"
        )
        self.cart_icon = page.locator(".shopping_cart_link")
         # Cart item count
        self.cart_badge = page.locator(".shopping_cart_badge")

    #add product to cart
    def add_product_to_cart(self):
        self.add_to_cart_button.click()

    #open cart
    def open_cart(self):
        self.cart_icon.click()

    # Get cart item count
    def get_cart_count(self):
      return self.cart_badge.inner_text()

