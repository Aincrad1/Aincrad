from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    CLIK_NAME = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    NAME = (By.CSS_SELECTOR, '[data-test="title"]')
    BASKET = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    REMOVE = (By.CSS_SELECTOR, '[data-test="remove-sauce-labs-backpack"]')
    CART_LINK = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    def get_clik_name(self):
        self.wait.until(EC.element_to_be_clickable(self.CLIK_NAME)).click()

    def get_title_name(self):
        self.wait.until(EC.visibility_of_element_located(self.CHECKOUT_BUTTON))
        title_name = self.wait.until(EC.visibility_of_element_located(self.NAME))
        return title_name.text

    def get_item(self):
        item_name = self.wait.until(EC.visibility_of_element_located(self.BASKET))
        return item_name.text

    def delete_sauce_labs_backpack(self):
        self.wait.until(EC.element_to_be_clickable(self.REMOVE)).click()
        self.wait.until(EC.invisibility_of_element_located(self.REMOVE))

    def get_item_basket(self):
        carty = self.driver.find_elements(*self.CART_LINK)
        return len(carty)