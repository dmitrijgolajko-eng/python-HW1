from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import allure  # Импортируем Allure для разметки


class LoginPage:
    """
    Класс для работы со страницей авторизации.

    :param driver: экземпляр веб-драйвера
    :param wait_timeout: время ожидания элементов в секундах
    """

    def __init__(self, driver, wait_timeout: int = 15):
        """
        Инициализация страницы авторизации.

        :param driver: веб-драйвер Selenium
        :param wait_timeout: время ожидания элементов (по умолчанию 15 секунд)
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    @allure.step("Открытие страницы авторизации")
    def open(self, base_url: str = "https://www.saucedemo.com") -> None:
        """
        Метод для открытия страницы авторизации.

        :param base_url: базовый URL страницы авторизации
        :return: None
        """
        with allure.step(f"Переход на страницу авторизации: {base_url}"):
            self.driver.get(base_url)

    @allure.step("Выполнение авторизации")
    def login(
            self,
            username: str,
            password: str
    ) -> None:
        """
        Метод для выполнения авторизации пользователя.

        :param username: имя пользователя
        :param password: пароль пользователя
        :return: None
        """
        with allure.step("Ожидание появления полей ввода"):
            user_input = self.wait.until(
                EC.visibility_of_element_located((By.ID, "user-name"))
            )
            pass_input = self.wait.until(
                EC.visibility_of_element_located((By.ID, "password"))
            )
            login_btn = self.wait.until(
                EC.element_to_be_clickable((By.ID, "login-button"))
            )

        with allure.step("Заполнение формы авторизации"):
            user_input.clear()
            user_input.send_keys(username)

            pass_input.clear()
            pass_input.send_keys(password)

            login_btn.click()
