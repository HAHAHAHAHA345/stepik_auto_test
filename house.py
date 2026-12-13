from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
import math
import time

browser = webdriver.Chrome()

browser.get("https://suninjuly.github.io/explicit_wait2.html")
def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

# говорим Selenium проверять в течение 5 секунд, пока кнопка не станет кликабельной
el = WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element ((By.ID, "price"),"$100")
    )
button = browser.find_element(By.ID,"book")
button.click()
print("Yes")

submit = browser.find_element(By.ID,"solve")
x = browser.find_element(By.ID,"input_value")
x = calc(x.text)
input = browser.find_element(By.ID,"answer")
input.send_keys(x)

browser.execute_script(
    "arguments[0].scrollIntoView();",
    submit
)
submit.click()
time.sleep(10)
