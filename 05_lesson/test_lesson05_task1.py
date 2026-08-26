from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def test_navigation(driver):
    wait = WebDriverWait(driver, 15)

    driver.get("https://www.wikipedia.org/")

    # Ищем заголовок главной страницы Википедии (он всегда есть)
    title_element = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h1")))

    driver.save_screenshot("debug_wiki.png")
    print("Page title:", driver.title)
    print("H1 text:", title_element.text)

    # Проверяем, что в тексте есть слово "Wikipedia" (это точно будет)
    assert "Wikipedia" in title_element.text

    # Опционально: можно проверить наличие поисковой строки
    search_box = wait.until(EC.presence_of_element_located((By.ID, "searchInput")))
    assert search_box is not None
