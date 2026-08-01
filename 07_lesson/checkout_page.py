from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver, wait_timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def fill_info(self, first_name: str, last_name: str, postal_code: str):
        first_input = self.wait.until(
            EC.visibility_of_element_located((By.ID, "first-name")))
        last_input = self.wait.until(
            EC.visibility_of_element_located((By.ID, "last-name")))
        zip_input = self.wait.until(
            EC.visibility_of_element_located((By.ID, "postal-code")))

        first_input.clear()
        first_input.send_keys(first_name)
        last_input.clear()
        last_input.send_keys(last_name)
        zip_input.clear()
        zip_input.send_keys(postal_code)

    def finish_checkout(self):
        finish_btn = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".cart_button")))
        finish_btn.click()
        