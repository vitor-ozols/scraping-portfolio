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

with open('lista2.txt', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for l in reader:

        try:
            driver.get(l[0]), time.sleep(5)
            driver.find_element('xpath', '//body').send_keys(Keys.PAGE_DOWN), time.sleep(2)
            driver.find_element('xpath', '//body').send_keys(Keys.PAGE_DOWN), time.sleep(12)

            xpaths = [
                '//*[@id="node-content"]/div[5]/div[1]/div/div[2]/a/img',
                '//*[@id="node-content"]/div[4]/div[1]/div/div[2]/a/img',
                ]

            b = True
            o = 0
            while b== True:
                try:
                    xpath_cor = '//div[@class="card-body"]//img[@data-loaded="true"]'
                    element = driver.find_element('xpath', xpath_cor)
                    webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
                    time.sleep(10)
                    b = False
                    break
                except:
                    driver.find_element('xpath', '//body').send_keys(Keys.PAGE_DOWN), time.sleep(2)
                    o = o + 1
                if o >= 10:
                    b = False
                    break

            try:
                driver.find_element('xpath', '//img[@class="zoomable"]')
                ok = True
            except:
                ok = False

            if ok == True:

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
        except:
            pass
