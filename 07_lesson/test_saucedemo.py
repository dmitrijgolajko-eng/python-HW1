import pytest
from webdriver_manager.firefox import GeckoDriverManager
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage

@pytest.fixture
def driver():
    options = FirefoxOptions()
    # options.add_argument("--headless")
    # можно раскомментировать, если нужно без окна
    service = FirefoxService(GeckoDriverManager().install())
    d = webdriver.Firefox(service=service, options=options)
    yield d
    d.quit()

def test_saucedemo_checkout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_to_cart_by_name("Sauce Labs Bolt T-Shirt")
    inventory_page.add_to_cart_by_name("Sauce Labs Onesie")
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_info(
        "Ivan", "Petrov", "12345")
    checkout_page.finish_checkout()

    total = cart_page.get_total()
    assert total == 58.29
    