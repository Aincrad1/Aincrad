import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
        ("standard_user", "wrong_password", "Username and password do not match any user in this service"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=[
        "locked_out_user",
        "wrong_password",
        "empty_username",
        "empty_password",
    ],
)
def test_invalid_login(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    error_text = login_page.get_error_text()
    assert expected_error in error_text, f"Ожидали '{expected_error}', получили: '{error_text}'"