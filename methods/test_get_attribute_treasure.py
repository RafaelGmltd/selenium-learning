from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/get_attribute.html")

    # 1. находим картинку сундука
    treasure = browser.find_element(By.ID, "treasure")

    # 2. берём valuex из атрибута
    x = treasure.get_attribute("valuex")

    # 3. считаем функцию
    y = calc(x)

    # 4. вводим ответ
    browser.find_element(By.ID, "answer").send_keys(y)

    # 5. checkbox
    browser.find_element(By.ID, "robotCheckbox").click()

    # 6. radiobutton
    browser.find_element(By.ID, "robotsRule").click()

    # 7. submit
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 8. alert с результатом
    alert = browser.switch_to.alert
    print(alert.text)
    alert.accept()

finally:
    time.sleep(10)
    browser.quit()