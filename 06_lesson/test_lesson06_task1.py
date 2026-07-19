from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import (expected_conditions as EC)


import os


def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)
    # увеличим таймаут, т.к. анимация может быть медленной
    screenshots_dir = "screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)

    try:
        # 1. Откройте страницу
        # https://the-internet.herokuapp.com/dynamic_loading/2
        driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

        # 2. Найдите и нажмите на кнопку "Start"
        start_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
        )
        start_button.click()

        # 3. Дождитесь появления текста "Hello World!"
        # На этой странице текст появляется в элементе с id="finish"
        hello_world_element = wait.until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )

        # 4. Сделайте скриншот страницы
        driver.save_screenshot(
            os.path.join(screenshots_dir, "hello_world.png")
        )

        # 5. Проверьте, что появившийся текст равен "Hello World!"
        assert hello_world_element.text == "Hello World!", \
            f"Ожидалось 'Hello World!', но было: {hello_world_element.text}"

    finally:
        driver.quit()
