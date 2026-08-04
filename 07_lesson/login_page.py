from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver, wait_timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self, base_url="https://www.saucedemo.com"):
        self.driver.get(base_url)

    def login(self, username: str, password: str):
        user_input = self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name")))
        pass_input = self.wait.until(
            EC.visibility_of_element_located((By.ID, "password")))
        login_btn = self.wait.until(EC.element_to_be_clickable(
            (By.ID, "login-button")))

        user_input.clear()
        user_input.send_keys(username)
        pass_input.clear()
        pass_input.send_keys(password)
        login_btn.click()
