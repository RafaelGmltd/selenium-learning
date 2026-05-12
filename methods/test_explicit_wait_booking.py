from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import math
import time


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


browser = webdriver.Chrome()

try:
    link = "http://suninjuly.github.io/explicit_wait2.html"
    browser.get(link)

    # ждём пока кнопка станет активной
    WebDriverWait(browser, 20).until(
        EC.element_to_be_clickable((By.ID, "book"))
    )

    # дополнительно проверяем цену
    price = browser.find_element(By.ID, "price").text
    print(price)

    # если цена 100 — кликаем
    if "$100" in price:

        button = browser.find_element(By.ID, "book")
        button.click()

        x_element = browser.find_element(By.ID, "input_value")
        x = x_element.text

        y = calc(x)

        answer = browser.find_element(By.ID, "answer")
        answer.send_keys(y)

        submit = browser.find_element(By.ID, "solve")
        submit.click()

        time.sleep(30)

finally:
    browser.quit()