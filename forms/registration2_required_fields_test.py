from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/registration2.html")

    # обязательные поля (ВАЖНО: правильные локаторы)
    browser.find_element(By.CSS_SELECTOR, ".form-control.first").send_keys("Ivan")
    browser.find_element(By.CSS_SELECTOR, ".form-control.second").send_keys("Petrov")
    browser.find_element(By.CSS_SELECTOR, ".form-control.third").send_keys("test@test.com")

    # submit
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    time.sleep(1)

    # проверка
    welcome_text = browser.find_element(By.TAG_NAME, "h1").text
    assert "Congratulations! You have successfully registered!" == welcome_text

finally:
    time.sleep(10)
    browser.quit()