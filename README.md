# Aincrad — UI Test Automation (SauceDemo)

Автоматизированные UI-тесты для интернет-магазина [SauceDemo](https://www.saucedemo.com/), написанные на Python с использованием паттерна Page Object Model (POM).

## Стек технологий
* **Python 3**
* **Pytest** — запуск тестов, фикстуры (`conftest.py`)
* **Selenium WebDriver** — взаимодействие с браузером и явные ожидания (`WebDriverWait`, `EC`)

## Структура проекта
* `pages/` — Page Object классы (`LoginPage`, `InventoryPage`, `CartPage`)
* `tests/` — тестовые сценарии (авторизация, каталог, работа с корзиной)
* `conftest.py` — фикстура инициализации Chrome с отключением системных всплывающих окон
* `requirements.txt` — зависимости проекта

## Запуск тестов локально
```bash
git clone https://github.com/Aincrad1/Aincrad.git
cd Aincrad
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```