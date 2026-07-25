import pytest
import os
from datetime import datetime


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Автоматически сохраняет скриншот, если тест упал (failed).
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace("/", "_").replace(":", "_")
            # Имя файла: screenshots/test_name_timestamp.png
            filename = f"screenshots/{test_name}_{timestamp}.png"

            try:
                driver.save_screenshot(filename)
                print(
                    f"\n⚠️  СКРИНШОТ ОШИБКИ СОХРАНЕН: "
                    f"{os.path.abspath(filename)}"
                )
            except Exception as e:
                print(f"\n❌ Не удалось сохранить скриншот ошибки: {e}")
