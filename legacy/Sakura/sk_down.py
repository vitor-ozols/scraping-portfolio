from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time, csv

def Wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            time.sleep(3)
            t = True

driver = webdriver.Chrome()

with open('files.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for l in reader:

        driver.get(l[0])
        time.sleep(3)

        from pynput.mouse import Button, Controller
        mouse = Controller()
        mouse.move(-3000, -3000)
        time.sleep(0.5)
        mouse.move(630, 400)
        mouse.click(Button.right)

        from pynput.keyboard import Key, Controller
        keyboard = Controller()
        keyboard.press(Key.down)
        time.sleep(1)
        keyboard.press(Key.down)
        time.sleep(1)
        keyboard.press(Key.down)
        time.sleep(1)
        keyboard.press(Key.enter)
        time.sleep(5)
        keyboard.type(l[1])
        time.sleep(2)
        keyboard.press(Key.enter)
        time.sleep(5)
driver.close()
