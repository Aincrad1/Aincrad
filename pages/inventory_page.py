from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    PRODUCTS = (By.CSS_SELECTOR, '[data-test="title"]')
    CART = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    CART_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")

    def get_title(self):
        return self.get_text(self.PRODUCTS)

    def get_products_count(self):
        return len(self.wait_all_visible(self.CART))

    def add_backpack_to_cart(self):
        self.click(self.CART_BUTTON)

    def get_cart_badge_text(self):
        return self.get_text(self.BADGE)



