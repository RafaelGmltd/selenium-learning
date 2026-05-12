from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

try:
    browser = webdriver.Chrome()
    browser.get("https://SunInJuly.github.io/execute_script.html")

    # получаем x
    x = int(browser.find_element(By.ID, "input_value").text)

    # вычисляем значение
    y = str(math.log(abs(12 * math.sin(x))))

    # вводим ответ
    answer = browser.find_element(By.ID, "answer")
    answer.send_keys(y)

    # скроллим к кнопке
    button = browser.find_element(By.TAG_NAME, "button")

    browser.execute_script(
        "return arguments[0].scrollIntoView(true);",
        button
    )

    # checkbox
    browser.find_element(By.ID, "robotCheckbox").click()

    # radiobutton
    browser.find_element(By.ID, "robotsRule").click()

    # submit
    button.click()

    # выводим alert
    alert = browser.switch_to.alert
    print(alert.text)
    alert.accept()

finally:
    time.sleep(10)
    browser.quit()