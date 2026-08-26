from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class InventoryPage:
    def __init__(self, driver, wait_timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def add_to_cart_by_name(self, product_name: str):
        # Локатор: кнопка «Add to cart» рядом с нужным товаром
        btn_xpath = (f"//div[contains(@class, 'inventory_item') "
                     f"and .//div[normalize-space()='{product_name}']]//"
                     f"button["
                     f"normalize-space()='Add to cart']")
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, btn_xpath)))
        btn.click()

    def go_to_cart(self):
        cart_link = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".shopping_cart_link")))
        cart_link.click()
