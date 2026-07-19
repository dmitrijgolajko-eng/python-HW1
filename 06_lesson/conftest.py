import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    try:
        yield drv
    finally:
        drv.quit()
