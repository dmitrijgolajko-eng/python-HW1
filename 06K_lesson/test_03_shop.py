import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager


def save_screenshot(driver, test_name):
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshots/{test_name}_{timestamp}.png"
    try:
        driver.save_screenshot(filename)
        print(f"📸 Скриншот сохранён: {filename}")
    except Exception as e:
        print(f"❌ Ошибка при сохранении скриншота: {e}")


@pytest.fixture
def driver():
    options = webdriver.FirefoxOptions()
    options.add_argument("--window-size=1920,1080")
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=options)
    yield driver
    driver.quit()


def test_sauce_demo_checkout_flow(driver):
    url = "https://www.saucedemo.com/"
    print(f"🌐 Открываем сайт магазина: {url}")
    driver.get(url)

    wait = WebDriverWait(driver, 10)

    # --- ШАГ 1: Авторизация ---
    print("🔐 Авторизуемся как standard_user...")
    username_input = wait.until(EC.element_to_be_clickable(
        (By.ID, "user-name"))
    )
    password_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")

    username_input.send_keys("standard_user")
    password_input.send_keys("secret_sauce")
    login_button.click()

    wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_list"))
    )
    print("✅ Авторизация успешна.")

    # --- ШАГ 2: Добавление товаров в корзину ---
    items_to_add = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie"
    ]

    for item_name in items_to_add:
        print(f"🛒 Добавляем товар: '{item_name}'...")
        item_id_suffix = item_name.lower().replace(" ", "-")
        add_button_locator = (By.ID, f"add-to-cart-{item_id_suffix}")
        add_button = wait.until(EC.element_to_be_clickable(add_button_locator))
        add_button.click()

        remove_button_locator = (By.ID, f"remove-{item_id_suffix}")
        wait.until(EC.element_to_be_clickable(remove_button_locator))
        print(f"✅ Товар '{item_name}' добавлен в корзину.")

    # --- ШАГ 3: Переход в корзину и Checkout ---
    print("🛒 Переходим в корзину...")
    cart_icon = wait.until(EC.element_to_be_clickable(
        (By.CLASS_NAME, "shopping_cart_link"))
    )
    cart_icon.click()

    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "cart_item")))
    print("✅ На странице корзины.")

    print("💳 Нажимаем Checkout...")
    checkout_button = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )
    checkout_button.click()

    # --- ШАГ 4: Заполнение формы ---
    print("📝 Заполняем форму данными...")
    first_name_input = wait.until(EC.element_to_be_clickable(
        (By.ID, "first-name"))
    )
    last_name_input = driver.find_element(By.ID, "last-name")
    postal_code_input = driver.find_element(By.ID, "postal-code")
    continue_button = driver.find_element(By.ID, "continue")

    first_name_input.send_keys("Ivan")
    last_name_input.send_keys("Petrov")
    postal_code_input.send_keys("123456")
    continue_button.click()
    print("✅ Форма отправлена, переход к итоговой странице.")

    # --- ШАГ 5: Проверка итоговой стоимости ---
    print("💰 Читаем итоговую стоимость...")
    total_label_locator = (By.CLASS_NAME, "summary_total_label")
    total_element = wait.until(
        EC.visibility_of_element_located(total_label_locator)
    )

    total_text = total_element.text
    print(f"📄 Текст на странице: '{total_text}'")

    expected_prefix = "Total: $"

    if total_text.startswith(expected_prefix):
        # Отрезаем префикс и оставляем только сумму
        calculated_total = total_text[len(expected_prefix):]
    else:
        # Фоллбэк: если формат вдруг изменится, берем всё после знака $
        parts = total_text.split("$")
        if len(parts) > 1:
            calculated_total = parts[-1]
        else:
            calculated_total = total_text

    expected_total = "58.29"
    print(f"🔍 Сравниваем: Получено '{calculated_total}', "
          f"Ожидается '{expected_total}'")

    assert calculated_total == expected_total, (
        f"❌ Ошибка! "f"Ожидалась сумма "
        f"${expected_total}, но получили ${calculated_total}"
    )

    print("✅ ТЕСТ ПРОЙДЕН УСПЕШНО! Итоговая сумма верна.")
    save_screenshot(driver, "test_shop_success")
