import pytest
from webdriver_manager.firefox import GeckoDriverManager
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import allure  # Импортируем Allure
from allure import severity, severity_level

from .login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


# Фикстура для драйвера
@pytest.fixture
def driver():
    options = FirefoxOptions()
    # options.add_argument("--headless")
    service = FirefoxService(GeckoDriverManager().install())
    d = webdriver.Firefox(service=service, options=options)
    yield d
    d.quit()


@allure.feature("Оформление заказа")
@allure.story("Полный сценарий покупки")
@allure.title("Тест оформления заказа с несколькими товарами")
@allure.description("Тест проверяет полный сценарий покупки: "
                    "вход, добавление товаров, оформление заказа")
@severity(severity_level.BLOCKER)
def test_saucedemo_checkout(driver):
    """
    Тест проверяет полный сценарий покупки:
    - Вход в систему
    - Добавление товаров в корзину
    - Оформление заказа
    - Проверка итоговой суммы
    """
    with allure.step("Авторизация в системе"):
        login_page = LoginPage(driver)
        login_page.open()

        with allure.step("Вход с учетными данными"):
            login_page.login("standard_user", "secret_sauce")

    with allure.step("Работа с каталогом товаров"):
        inventory_page = InventoryPage(driver)

        with allure.step("Добавление товаров в корзину"):
            inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
            inventory_page.add_to_cart_by_name("Sauce Labs Bolt T-Shirt")
            inventory_page.add_to_cart_by_name("Sauce Labs Onesie")

        with allure.step("Переход в корзину"):
            inventory_page.go_to_cart()

    with allure.step("Оформление заказа"):
        cart_page = CartPage(driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)

        with allure.step("Заполнение информации о покупателе"):
            checkout_page.fill_info(
                "Ivan", "Petrov", "12345"
            )

        with allure.step("Завершение оформления"):
            checkout_page.finish_checkout()

    with allure.step("Проверка итоговой суммы"):
        total = cart_page.get_total()
        allure.attach(
            name="Итоговая сумма заказа",
            body=str(total),
            attachment_type=allure.attachment_type.TEXT
        )
        assert total == 58.29, f"Ожидаемая сумма: 58.29, фактическая: {total}"
