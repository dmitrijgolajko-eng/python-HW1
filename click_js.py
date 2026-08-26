import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("http://uitestingplayground.com/animation")

# Ждём и нажимаем серую кнопку
grey_button = wait.until(
    EC.presence_of_element_located((By.ID, "animationButton"))
)
grey_button.click()

# Ждём, пока синяя кнопка станет кликабельной
blue_button = wait.until(
    EC.element_to_be_clickable((By.ID, "movingTarget"))
)

# ПРАВИЛЬНЫЙ JS-клик: arguments[0] — это blue_button
driver.execute_script("arguments[0].click();", blue_button)

time.sleep(3)

driver.quit()
