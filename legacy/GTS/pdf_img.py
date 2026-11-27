import time
from selenium import webdriver
import base64



out = r'D:\Python\GTS\imagens' + '\\'

driver = webdriver.Chrome()
time.sleep(5)

for r in range(5, 59):
    pg = r'G:/Meu Drive/Compartilhado/GTS/html/pymupdf-page-' + str(r) + '.html'
    driver.get(pg)
    time.sleep(2)
    try:
        data = driver.find_element('xpath', '//img').get_attribute('src')
    except:
        continue
    image_name = str(driver.find_element('xpath', '//body').text).split('\n')
    for im in image_name:
        if im.find('GTS') == -1 and im.find('-') > -1:
            nome = im + "_" + str(r) + "_" + '.png'

    from pynput.mouse import Button, Controller
    mouse = Controller()
    mouse.move(-3000, -3000)
    time.sleep(0.5)
    mouse.move(667, 667)
    mouse.click(Button.right)
    time.sleep(2)

    from pynput.keyboard import Key, Controller
    keyboard = Controller()
    keyboard.press(Key.down)
    time.sleep(0.5)
    keyboard.press(Key.down)
    time.sleep(0.5)
    keyboard.press(Key.enter)
    time.sleep(3)
    keyboard.type(nome)
    time.sleep(1)
    keyboard.press(Key.enter)
