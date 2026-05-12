from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


try:
    # открываем браузер
    browser = webdriver.Chrome()

    # открываем страницу
    browser.get("http://suninjuly.github.io/redirect_accept.html")

    # нажимаем кнопку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # переключаемся на новую вкладку
    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

    # получаем x
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text

    # считаем функцию
    y = calc(x)

    # вводим ответ
    answer = browser.find_element(By.ID, "answer")
    answer.send_keys(y)

    # submit
    submit = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit.click()

    # ждём чтобы увидеть код
    time.sleep(30)

finally:
    browser.quit()