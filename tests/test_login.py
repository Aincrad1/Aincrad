from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage



def test_successful_login(driver):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)
    username = driver.find_element(By.ID, "user-name")
    username.send_keys("standard_user")
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert "inventory.html" in driver.current_url, f"Ожидали 'inventory.html' в URL, но получили: {driver.current_url}"
    message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
    assert message.text == "Products", f"Ожидали 'Products', получили: {message.text}"


def test_locked_out_user(driver):
    page = LoginPage(driver)
    page.open()
    page.login("locked_out_user", "secret_sauce")
    error_text = page.get_error_text()
    assert "Sorry, this user has been locked out" in error_text, f"Неожиданная ошибка: {error_text}"