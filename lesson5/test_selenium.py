from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, WebDriverException

# Настройка опций Chrome
options = Options()
# options.add_argument("--headless")  # раскомментируй для запуска без окна браузера
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")

driver = None

try:
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(15)

    driver.get("https://example.com")
    print("✅ Браузер открылся, страница загружена!")
    print(f"Заголовок страницы: {driver.title}")

except TimeoutException:
    print("❌ Ошибка: страница не загрузилась за отведённое время.")
except WebDriverException as e:
    print(f"❌ Ошибка WebDriver: {e}")
except Exception as e:
    print(f"❌ Произошла непредвиденная ошибка: {e}")
finally:
    if driver is not None:
        driver.quit()
        print("🏁 Браузер закрыт.")