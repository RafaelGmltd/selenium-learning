from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

try:
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/selects1.html")

    # 1. считываем числа
    num1 = int(browser.find_element(By.ID, "num1").text)
    num2 = int(browser.find_element(By.ID, "num2").text)

    # 2. считаем сумму
    result = num1 + num2

    # 3. работаем с выпадающим списком
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_visible_text(str(result))

    # 4. submit
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 5. alert с результатом
    alert = browser.switch_to.alert
    print(alert.text)
    alert.accept()

finally:
    time.sleep(10)
    browser.quit()