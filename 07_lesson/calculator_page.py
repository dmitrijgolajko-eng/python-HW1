from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class CalculatorPage:
    def __init__(self, driver, wait_timeout=60):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self,
             url="https://bonigarcia.dev/"
                 "selenium-webdriver-java/slow-calculator.html"):
        self.driver.get(url)

    def set_delay(self, delay_seconds: int):
        locator = (By.CSS_SELECTOR, "#delay")
        input_delay = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        input_delay.clear()
        input_delay.send_keys(str(delay_seconds))

    def click_button(self, button_text: str):
        # Ищем span с классом btn. normalize-space
        # ищет текст внутри элемента и всех вложенных
        locator = (
            By.XPATH,
            f"//div[@id='calculator']//span[contains(@class, 'btn') "
            f"and normalize-space(.//text())='{button_text}']"
        )

        btn = self.wait.until(EC.element_to_be_clickable(locator))
        btn.click()

    def get_result(self) -> str:
        locator = (By.ID, "calculator")
        wait = WebDriverWait(self.driver, 60, poll_frequency=1.0)

        print("Начинаем явное ожидание появления '15'...")

        try:
            # Ждем, пока в тексте элемента появится "15"
            wait.until(EC.text_to_be_present_in_element(locator, "15"))
            print("Условие выполнено! '15' найдено.")
            return "15"

        except Exception as e:
            final_text = ""
            try:
                final_text = self.driver.find_element(*locator).text
            except Exception:
                pass

            raise TimeoutError(
                f"Не дождались '15' за 60 сек. Текущий текст: '{final_text}'"
            ) from e
