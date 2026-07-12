from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_multiple_elements():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://httpbin.org/links/10")

        # 1. find_elements возвращает СПИСОК всех ссылок
        links = wait.until(EC.presence_of_all_elements_located(
            (By.TAG_NAME, "a")))

        print(f"✅ Найдено ссылок: {len(links)}")
        assert len(links) > 0, "На странице нет ссылок!"

        # 2. Цикл для проверки видимости (как ты и хотел)
        for i, link in enumerate(links):
            if not link.is_displayed():
                print(f"⚠️ Ссылка №{i} существует, но не видна")

        # 3. САМОЕ ВАЖНОЕ: берем ПЕРВЫЙ элемент списка через [0]
        first_link_text = links[0].text

        # Проверка для отладки: если увидишь эту строку в логе —
        # ты запустил ПРАВИЛЬНЫЙ файл
        print(f"🔍 DEBUG: Текст первой ссылки = '{first_link_text}'")
        print(f"🔍 DEBUG: Тип links = {type(links)}, "
              f"Тип links[0] = {type(links[0])}")

        assert "1" in first_link_text, \
            f"В тексте первой ссылки нет '1'. Текст: '{first_link_text}'"

        print("✅ Тест пройден!")

    except Exception as e:
        print(f"❌ Ошибка: {e}")
        driver.save_screenshot("error_screenshot.png")
        raise  # Просто raise — это лучшая практика
    finally:
        driver.quit()
