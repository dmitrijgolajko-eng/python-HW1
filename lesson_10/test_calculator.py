import pytest
from .calculator_page import CalculatorPage
import allure  # Импортируем Allure
from allure import severity, severity_level


# Фикстура для драйвера
@pytest.fixture
def driver():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.chrome.service import Service

    options = Options()
    service = Service(ChromeDriverManager().install())
    d = webdriver.Chrome(service=service, options=options)
    yield d
    d.quit()


@allure.feature("Калькулятор")
@allure.story("Проверка сложения")
@allure.title("Тест сложения двух чисел с задержкой")
@allure.description(
    "Тест проверяет корректность работы калькулятора"
    " с задержкой при сложении 7 + 8")
@severity(severity_level.BLOCKER)
def test_slow_calculator(driver):
    """
    Тест проверяет работу калькулятора с задержкой:
    - Открывает страницу
    - Устанавливает задержку
    - Выполняет вычисление 7 + 8
    - Проверяет результат
    """
    with allure.step("Подготовка страницы калькулятора"):
        page = CalculatorPage(driver)
        page.open()

        with allure.step("Установка задержки 45 секунд"):
            page.set_delay(45)

    with allure.step("Выполнение вычислений"):
        with allure.step("Ввод числа 7"):
            page.click_button("7")

        with allure.step("Нажатие кнопки сложения"):
            page.click_button("+")

        with allure.step("Ввод числа 8"):
            page.click_button("8")

        with allure.step("Получение результата"):
            page.click_button("=")

    with allure.step("Проверка результата"):
        result = page.get_result()
        allure.attach(
            name="Полученный результат",
            body=result,
            attachment_type=allure.attachment_type.TEXT
        )
        assert result == "15", f"Ожидалось 15, получено {result}"
