from time import sleep
from selenium import webdriver


driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://gitflic.ru/")


driver.add_cookie({
    "name": "SESSION",
    "value": "ODg3MjAzZDYtZTY4MS00MjNkLWEwZTEtYzUyMjM4MTY2OGZm",
    "domain": "gitflic.ru",
})

driver.add_cookie({
    "name": "cookiesAccepted",
    "value": "true",
    "domain": "gitflic.ru",
})

driver.refresh()
driver.get("https://gitflic.ru/user/dmitrygolaiko")

sleep(5)

driver.delete_all_cookies()
driver.refresh()
sleep(5)

driver.quit()