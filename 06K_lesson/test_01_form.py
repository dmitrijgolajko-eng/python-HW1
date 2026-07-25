import pytest
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from datetime import datetime


# --- Вспомогательная функция для сохранения скриншота ---
def save_screenshot(driver, test_name):
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshots/{test_name}_{timestamp}.png"

    try:
        driver.save_screenshot(filename)
        print(f"📸 СКРИНШОТ УСПЕХА СОХРАНЕН: {filename}")
    except Exception as e:
        print(f"❌ Ошибка при сохранении скриншота: {e}")


@pytest.fixture
def driver():
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-notifications")
    service = EdgeService(EdgeChromiumDriverManager().install())
    driver = webdriver.Edge(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_form_validation_on_result_page(driver):
    url = "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
    driver.get(url)
    wait = WebDriverWait(driver, 30)

    # --- ШАГ 1: Находим все поля формы (с защитой от KeyError) ---
    raw_inputs = driver.find_elements(By.CSS_SELECTOR, "form input[name]")
    inputs = {inp.get_attribute("name"): inp for inp in raw_inputs}

    test_data = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "zip-code": "",  # Оставляем пустым специально
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro"
    }

    # Проверка: все ли нужные поля найдены? Если нет - сразу понятное сообщение
    missing_keys = [k for k in test_data.keys() if k not in inputs]
    if missing_keys:
        pytest.fail(
            f"Не найдены поля формы: {missing_keys}. Доступные поля: "
            f"{list(inputs.keys())}"
        )

    # --- ШАГ 2: ВВОДИМ ДАННЫЕ и ПРОВЕРЯЕМ ВВОД (Проверка value) ---
    print("🔢 Ввод данных и проверка значений в полях...")
    for name, value in test_data.items():
        field = inputs[name]
        field.send_keys(value)
        actual_value = field.get_attribute("value")
        assert actual_value == value, (
            f"Ошибка ввода: в поле '{name}' ожидалось '{value}', "
            f"но найдено '{actual_value}'")

    print("✅ Все данные успешно введены и проверены по атрибуту value.")

    # --- ШАГ 3: НАЖИМАЕМ SUBMIT ---
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )
    submit_btn.click()
    print("🖱️ Кнопка Submit нажата.")

    # --- ШАГ 4: Ждем перехода на НОВУЮ страницу (где живут алерты) ---
    print("🌐 Ждем загрузки страницы результатов с алертами...")
    wait.until(lambda d: "submitted" in d.current_url)
    print(f"✅ Страница результатов загружена: {driver.current_url}")

    # --- ШАГ 5: ПРОВЕРКА ЦВЕТОВ (через классы алертов на новой странице) ---

    # 5.1 Проверяем, что у пустого Zip code ЕСТЬ красный алерт (alert-danger)
    zip_alert = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "div.alert.alert-danger#zip-code"))
    )

    assert "N/A" in zip_alert.text, "В алерте для Zip code нет текста 'N/A'"
    assert "alert-danger" in zip_alert.get_attribute("class"), \
        "Алерт для Zip code не имеет класса alert-danger (не красный)"
    print("✅ Поле Zip code подсвечено красным (через алерт).")

    # 5.2 Проверяем, что у ЗАПОЛНЕННЫХ полей НЕТ красных алертов
    filled_fields = [
        "first-name", "last-name", "address", "e-mail",
        "phone", "city", "country", "job-position", "company"
    ]

    for field_name in filled_fields:
        try:
            bad_alert = driver.find_element(
                By.CSS_SELECTOR, f"div.alert.alert-danger#{field_name}"
            )
            assert False, (f"Ошибка: У заполненного поля '{field_name}' "
                           f"появился красный алерт! Текст: {bad_alert.text}")
        except Exception:
            # Элемент не найден -> это хорошо, алерта нет
            pass

    print("✅ У всех заполненных полей нет красных алертов (они валидны).")

    # --- ШАГ 6: Финальная проверка текста (данные пользователя) ---
    assert "Иван" in driver.page_source, \
        "Имя 'Иван' не найдено на странице результатов."
    assert "Петров" in driver.page_source, "Фамилия 'Петров' не найдена."
    assert "Ленина, 55-3" in driver.page_source, "Адрес не найден."
    assert "test@skypro.com" in driver.page_source, "Email не найден."
    assert "+7985899998787" in driver.page_source, "Телефон не найден."
    assert "Москва" in driver.page_source, "Город не найден."
    assert "Россия" in driver.page_source, "Страна не найдена."
    assert "QA" in driver.page_source, "Должность не найдена."
    assert "SkyPro" in driver.page_source, "Компания не найдена."

    # --- ДОБАВЛЕНО: Сохранение скриншота успешного результата ---
    save_screenshot(driver, "test_form_validation_on_result_page")

    print("🎉 ТЕСТ ПРОЙДЕН УСПЕШНО!")
