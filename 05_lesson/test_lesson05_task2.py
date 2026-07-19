from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submission():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://httpbin.org/forms/post")

        # 1. Заполняем поле Customer name (name="custname")
        name_input = wait.until(EC.presence_of_element_located((By.NAME,
                                                                "custname")))
        name_input.clear()
        name_input.send_keys("Дима")

        # 2. Находим кнопку "Submit order" по тексту внутри тега <button>
        # normalize-space() убирает лишние пробелы, делая поиск устойчивым
        submit_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//button[normalize-space()="Submit order"]')
        ))

        # 3. Нажимаем кнопку
        submit_btn.click()

        # 4. Проверяем, что произошел редирект на страницу /post
        wait.until(lambda d: "/post" in d.current_url)
        assert "/post" in driver.current_url, \
            f"Ожидался URL с /post, но получен: {driver.current_url}"

        print("✅ Тест пройден: форма отправлена, редирект успешен!")

    except Exception as e:
        print(f"❌ Ошибка: {e}")
        driver.save_screenshot("error_screenshot.png")
        raise e
    finally:
        driver.quit()
