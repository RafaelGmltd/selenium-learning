from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    # открываем браузер
    browser = webdriver.Chrome()

    # открываем страницу
    browser.get("http://suninjuly.github.io/file_input.html")

    # заполняем форму
    first_name = browser.find_element(By.NAME, "firstname")
    first_name.send_keys("Rafael")

    last_name = browser.find_element(By.NAME, "lastname")
    last_name.send_keys("Test")

    email = browser.find_element(By.NAME, "email")
    email.send_keys("test@test.com")

    # получаем путь к текущей папке
    current_dir = os.path.abspath(os.path.dirname(__file__))

    # путь к файлу
    file_path = os.path.join(current_dir, "text.txt")

    # находим input для загрузки файла
    file_input = browser.find_element(
        By.CSS_SELECTOR,
        'input[type="file"]'
    )

    # загружаем файл
    file_input.send_keys(file_path)

    # нажимаем Submit
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # ждём чтобы увидеть код
    time.sleep(30)

finally:
    browser.quit()