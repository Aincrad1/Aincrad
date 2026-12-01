from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CLIK_NAME = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    NAME = (By.CSS_SELECTOR, '[data-test="title"]')
    BASKET = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    REMOVE = (By.CSS_SELECTOR, '[data-test="remove-sauce-labs-backpack"]')
    CART_LINK = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_clik_name(self):
        self.click(self.CLIK_NAME)

    def get_title_name(self):
        self.wait_visible(self.CHECKOUT_BUTTON)
        return self.get_text(self.NAME)

    def get_item(self):
        return self.get_text(self.BASKET)

    def delete_sauce_labs_backpack(self):
        self.click(self.REMOVE)
        self.wait_invisible(self.REMOVE)

    def get_item_basket(self):
        return len(self.find_elements(self.CART_LINK))