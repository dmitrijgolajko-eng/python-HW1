from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_navigation():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        start_url = "https://httpbin.org/"
        driver.get(start_url)

        # Локатор по href — самый стабильный вариант
        link = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'a[href="/forms/post"]')))
        link.click()

        assert "/forms/post" in driver.current_url, \
            f"Ожидался URL с /forms/post, но получен: {
                driver.current_url}"

        driver.back()

        assert driver.current_url == start_url, f"Ожидался URL {
            start_url}, но получен: {driver.current_url}"

    finally:
        driver.quit()
