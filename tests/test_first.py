def test_open_saucedemo(driver):
    driver.get("https://www.saucedemo.com/")
    assert "Swag Labs" in driver.title, f"Неверный заголовок: {driver.title}"
    assert "saucedemo.com" in driver.current_url, f"Неверный URL: {driver.current_url}"