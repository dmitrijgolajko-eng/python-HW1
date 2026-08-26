from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import allure  # Импортируем Allure для разметки


class InventoryPage:
    """
    Класс для работы со страницей каталога товаров.

    :param driver: экземпляр веб-драйвера
    :param wait_timeout: время ожидания элементов в секундах
    """

    def __init__(self, driver, wait_timeout: int = 15):
        """
        Инициализация страницы каталога.

        :param driver: веб-драйвер Selenium
        :param wait_timeout: время ожидания элементов (по умолчанию 15 секунд)
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_timeout)

    @allure.step("Добавление товара в корзину")
    def add_to_cart_by_name(self, product_name: str):
        # Локатор для карточки товара
        item_locator = (By.XPATH,
                        f"//div[contains(@class, 'inventory_item') and .//div[normalize-space()='{product_name}']]")

        # 1. Ждем и находим карточку товара
        item_element = self.wait.until(EC.presence_of_element_located(item_locator))

        # 2. Ищем кнопку внутри найденного элемента
        # Обратите внимание на точку в начале XPath: ".//" означает "искать внутри текущего элемента"
        btn_locator = (By.XPATH, ".//button[normalize-space()='Add to cart']")

        # Находим кнопку
        add_btn = item_element.find_element(*btn_locator)

        # 3. Ждем, пока кнопка станет кликабельной, и кликаем
        self.wait.until(EC.element_to_be_clickable(add_btn)).click()

    def go_to_cart(self) -> None:
        """
        Метод для перехода в корзину.

        :return: None
        """
        with allure.step("Ожидание появления ссылки на корзину"):
            cart_link = self.wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, ".shopping_cart_link")
                )
            )

        with allure.step("Переход в корзину"):
            cart_link.click()
