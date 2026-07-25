import os
import pytest
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def save_screenshot(driver, test_name: str) -> None:
    """Сохраняет скриншот теста в папку screenshots."""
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
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    # Объединяем excludeSwitches в один вызов
    options.add_experimental_option(
        "excludeSwitches", ["enable-logging", "enable-automation"]
    )
    options.add_experimental_option("useAutomationExtension", False)

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )

    yield driver
    driver.quit()


def _click_button_by_text(driver, text: str) -> None:
    js_script = f"""
        var buttons = document.querySelectorAll('#calculator .keys span.btn');
        var targetButton = Array.from(buttons).find(
            btn => btn.innerText.trim() === '{text}'
        );
        if (targetButton) {{
            targetButton.click();
            return true;
        }}
        return false;
    """
    result = driver.execute_script(js_script)
    if not result:
        raise Exception(f"❌ Не удалось найти и кликнуть кнопку '{text}'!")
    print(f"✅ Нажата кнопка: '{text}'")


def test_calculator_sequence_7_plus_8(driver):
    url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    print(f"🌐 Открываем страницу: {url}")
    driver.get(url)

    wait = WebDriverWait(driver, 120)

    # --- ШАГ 1: Установка задержки 45 сек ---
    delay_input = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#delay"))
    )
    delay_input.clear()
    delay_input.send_keys("45")
    print("⏳ Задержка 45 сек установлена.")

    # --- ШАГ 2: Ждём появления кнопок калькулятора ---
    button_container_locator = (By.CSS_SELECTOR, "#calculator .keys span.btn")
    print("🔍 Ждём появления кнопок в интерфейсе...")

    def buttons_present(drv):  # <-- ИСПРАВЛЕНИЕ: добавлен параметр drv
        buttons = drv.find_elements(*button_container_locator)
        return len(buttons) > 0

    wait.until(buttons_present)
    print("✅ Кнопки готовы к взаимодействию.")

    # --- ШАГ 3: Выполняем последовательность нажатий ---
    _click_button_by_text(driver, "7")
    _click_button_by_text(driver, "+")
    _click_button_by_text(driver, "8")
    _click_button_by_text(driver, "=")

    # --- ШАГ 4: Проверка результата (Assert) ---
    result_locator = (By.CSS_SELECTOR, "#calculator .screen")
    print("⌛ Ждём появления поля результата (.screen)...")

    result_element = wait.until(
        EC.presence_of_element_located(result_locator)
    )
    print("✅ Поле результата найдено.")

    print("⌛ Ждём появления цифры '15' в поле результата...")

    def check_result_is_15(drv):
        # <-- Тоже добавляем параметр, чтобы было единообразно
        text = result_element.text.strip()
        return text == "15"

    wait.until(check_result_is_15)

    print("✅ ТЕСТ ПРОЙДЕН УСПЕШНО! Результат равен 15.")
    save_screenshot(driver, "test_calc_7_plus_8_success")
