from selenium import webdriver
from selenium.webdriver.common.by import By

link = "http://suninjuly.github.io/simple_form_find_task.html"

browser = webdriver.Chrome()
browser.get(link)

# если есть обязательные поля — их лучше заполнить
input1 = browser.find_element(By.TAG_NAME, "input")
input1.send_keys("test")

# кнопка по ID
button = browser.find_element(By.ID, "submit_button")
button.click()

browser.quit()