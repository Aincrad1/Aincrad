from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_product_to_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)

    title = inventory_page.get_title()
    assert title == "Products", f"Ожидали заголовок 'Products', получили: '{title}'"

    products_count = inventory_page.get_products_count()
    assert products_count == 6, f"Ожидали 6 товаров в каталоге, нашли: {products_count}"

    inventory_page.add_backpack_to_cart()

    badge_text = inventory_page.get_cart_badge_text()
    assert badge_text == "1", f"Ожидали '1' на счётчике корзины, получили: '{badge_text}'"

def test_item_cart(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)

    cart_page = CartPage(driver)

    inventory_page.add_backpack_to_cart()

    cart_page.get_clik_name()

    title_name_text = cart_page.get_title_name()
    assert title_name_text == "Your Cart", f"Ожидали заголовок 'Your Cart', получили: '{title_name_text}'"

    backpack_name_text = cart_page.get_item()
    assert backpack_name_text == "Sauce Labs Backpack", f"Ожидали заголовок 'Sauce Labs Backpack', получили: '{backpack_name_text}'"

    cart_page.delete_sauce_labs_backpack()

    delete_text = cart_page.get_item_basket()
    assert delete_text == 0, f"Ожидали '0' на счётчике корзины, получили: '{delete_text}'"
