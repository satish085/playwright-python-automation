from playwright.sync_api import Page
class CartPage:

    def __init__(self,page:Page):
        self.page=page

       # Locators
        self.cart_item = page.locator(".cart_item")
        self.product_name = page.locator(".cart_item .inventory_item_name")
        self.product_price = page.locator(".cart_item .inventory_item_price")
        self.remove_button = page.get_by_role("button", name="Remove")

       #verifying product is present or not 
    def _is_product_added(self):
            return self.cart_item.is_visible()

       #remove product from cart
    def remove_product(self):
          self.remove_button.first.click()