from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

# функция из задания
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/math.html")

    # 1. считываем x
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text

    # 2. считаем функцию
    y = calc(x)

    # 3. вводим ответ
    answer_input = browser.find_element(By.ID, "answer")
    answer_input.send_keys(y)

    # 4. checkbox "I'm the robot"
    browser.find_element(By.ID, "robotCheckbox").click()

    # 5. radiobutton "Robots rule!"
    browser.find_element(By.ID, "robotsRule").click()

    # 6. submit
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 7. alert с результатом
    alert = browser.switch_to.alert
    result = alert.text
    print(result)
    alert.accept()

finally:
    time.sleep(10)
    browser.quit()