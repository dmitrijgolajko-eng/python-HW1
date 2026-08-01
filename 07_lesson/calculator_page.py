from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class CalculatorPage:
    def __init__(self, driver, wait_timeout=60):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    def open(self, url=
    "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"):
        self.driver.get(url)

    def set_delay(self, delay_seconds: int):
        input_delay = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#delay")))
        input_delay.clear()
        input_delay.send_keys(str(delay_seconds))

    def click_button(self, button_text: str):
        # Ищем span с классом btn (как видно в твоем HTML: class="btn btn-outline-primary")
        # normalize-space(.//text()) ищет текст внутри самого span и ВСЕХ его вложенных элементов (включая ya-tr-span)
        locator = (By.XPATH,
                   f"//div[@id='calculator']//span[contains(@class, 'btn') and normalize-space(.//text())='{button_text}']")

        # Ждем, пока элемент станет кликабельным (это учтет задержку в 45 сек)
        btn = self.wait.until(EC.element_to_be_clickable(locator))
        btn.click()


    def get_result(self) -> str:
        # Локатор на контейнер калькулятора
        locator = (By.ID, "calculator")

        # НАСТРОЙКА ОЖИДАНИЯ:
        # 1. WebDriverWait(driver, timeout) - ждем максимум 60 сек (с запасом на твои 45)
        # 2. poll_frequency=1.0 - проверяем раз в секунду (чтобы не спамить в консоль)
        wait = WebDriverWait(self.driver, 60, poll_frequency=1.0)

        print("Начинаем явное ожидание появления '15'...")

        try:
            # ЯВНОЕ ОЖИДАНИЕ:
            # Ждем, пока в тексте элемента с ID "calculator" появится подстрока "15".
            # Как только условие станет True, метод вернет сам элемент.
            element = wait.until(
                EC.text_to_be_present_in_element(locator, "15")
            )

            print("Условие выполнено! '15' найдено.")
            return "15"

        except Exception as e:
            # Если время вышло (60 сек), выбрасываем понятную ошибку
            final_text = ""
            try:
                final_text = self.driver.find_element(*locator).text
            except:
                pass
            raise TimeoutError(f"Не дождались '15' за 60 сек. Текущий текст: '{final_text}'") from e
