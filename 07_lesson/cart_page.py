import re
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class CartPage:
    def __init__(self, driver, wait_timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def checkout(self):
        checkout_btn = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".checkout_button")))
        checkout_btn.click()

    def get_total(self) -> float:
        # Ждем появления элемента с итоговой суммой
        total_el = self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".summary_total_label")))

        text = total_el.text

        # Ищем в тексте первое совпадение паттерна:
        # цифры, точка, цифры (например, 58.29)
        # Это игнорирует "\$", "Total:", пробелы и любые другие слова.
        match = re.search(r"[\d]+\.[\d]+", text)

        if match:
            return float(match.group())
        else:
            raise ValueError(
                f"Не удалось найти число в строке суммы: '{text}'")
