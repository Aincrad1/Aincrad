# Aincrad — UI Test Automation (SauceDemo)

Автоматизированные UI-тесты для интернет-магазина [SauceDemo](https://www.saucedemo.com/), построенные на базе паттерна Page Object Model (POM) с отчётностью в Allure.

## Стек и практики
* **Python 3**
* **Pytest** — фикстуры (`conftest.py`), хуки перехвата статуса теста, параметризация (`@pytest.mark.parametrize`)
* **Selenium WebDriver** — явные ожидания (`WebDriverWait`, `EC`), обёртки в базовом классе `BasePage`, конфигурация `ChromeOptions` для подавления системных окон браузера
* **Allure Report** — пошаговое логирование действий (`@allure.step`) и автоматическое прикрепление скриншотов при падении теста

## Структура проекта
* `pages/base_page.py` — базовый класс страницы с общими методами взаимодействия с DOM и ожиданиями
* `pages/` — Page Object классы (`LoginPage`, `InventoryPage`, `CartPage`), унаследованные от `BasePage`
* `tests/` — тестовые сценарии (позитивная и негативная авторизация, каталог, работа с корзиной)
* `conftest.py` — настройка драйвера Chrome и хук автоскриншотов при падении
* `requirements.txt` — зависимости проекта

## Запуск тестов локально
```bash
git clone [https://github.com/Aincrad1/Aincrad.git](https://github.com/Aincrad1/Aincrad.git)
cd Aincrad
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v --alluredir=allure-results --clean-alluredir
```

## Просмотр отчёта Allure
*(Требуется установленный Allure Commandline и Java)*
```bash
allure serve allure-results
```