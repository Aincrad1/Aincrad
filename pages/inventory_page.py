from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    PRODUCTS = (By.CSS_SELECTOR, '[data-test="title"]')
    CART = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    CART_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_backpack_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_BUTTON)).click()


    def get_title(self):
        products = self.wait.until(EC.visibility_of_element_located(self.PRODUCTS))
        return products.text

    def get_products_count(self):
        cart = self.wait.until(EC.visibility_of_all_elements_located(self.CART))
        return len(cart)

    def get_cart_badge_text(self):
        badge = self.wait.until(EC.visibility_of_element_located(self.BADGE))
        return badge.text



