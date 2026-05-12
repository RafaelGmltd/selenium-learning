from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/huge_form.html")

    # находим ВСЕ текстовые поля
    elements = browser.find_elements(By.TAG_NAME, "input")

    # заполняем каждое поле
    for element in elements:
        element.send_keys("test")

    # отправляем форму
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # даём время увидеть результат
    time.sleep(30)
    browser.quit()