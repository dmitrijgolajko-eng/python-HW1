import os
from dotenv import load_dotenv

load_dotenv()

# Бери из переменных окружения, а не хардкодь в код
USER1_SESSION = os.getenv("GITFLIC_USER1_SESSION")
USER2_SESSION = os.getenv("GITFLIC_USER2_SESSION")


def _set_session(driver, session_value):
    driver.add_cookie({
        "name": "SESSION",
        "value": session_value,
        "domain": "gitflic.ru"
    })
    driver.refresh()


def test_session_storage_auth(driver):
    screenshots_dir = "screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)

    # Пользователь 1
    driver.get("https://gitflic.ru/")
    _set_session(driver, USER1_SESSION)
    driver.get("https://gitflic.ru/user/dima1")
    url_user1 = driver.current_url

    # Разлогин
    driver.delete_all_cookies()

    # Пользователь 2
    driver.get("https://gitflic.ru/")
    _set_session(driver, USER2_SESSION)
    driver.get("https://gitflic.ru/user/dima2")
    url_user2 = driver.current_url

    driver.save_screenshot(os.path.join(screenshots_dir, "session_switch.png"))

    assert url_user1 != url_user2, f"URL совпали: {url_user1} vs {url_user2}"
