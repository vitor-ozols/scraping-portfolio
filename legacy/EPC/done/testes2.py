from os import environ as _legacy_environ
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
import csv, os
import time
import pytesseract
from datetime import datetime
from pynput.keyboard import Key, Controller
from PIL import Image, ImageGrab
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

user = _legacy_environ['LEGACY_USER']
senha = _legacy_environ['LEGACY_SENHA']

driver = webdriver.Ie(timeout=0)

driver.get('http://localhost:9000/EWA-net/Login/trySSO.do')
time.sleep(5)
driver.find_element('xpath', '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[5]/td[2]/input').send_keys(user)
time.sleep(0.25)
driver.find_element('xpath', '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[6]/td[2]/input').send_keys(senha)
time.sleep(0.25)
driver.find_element('xpath', '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[8]/td/input[1]').click()
time.sleep(4)
print("travou linha 26")

xpath = '//*[@id="Image88881"]'

try:
    driver.find_element('xpath', xpath).send_keys(Keys.ENTER)
except:
    pass

time.sleep(10)

verify_2 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(0, 0, 255, 255)), lang='eng'))
a_ = verify_2.find("Arquivo")
b_ = verify_2.find('Opgées')
c_ = verify_2.find("Localizar")
d_ = verify_2.find('Mercedes-Benz')
print(verify_2)

while a_ == -1 or b_ == -1 or c_ == -1 or d_ == -1:
    verify_2 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(0, 0, 255, 255)), lang='eng'))
    a_ = verify_2.find("Arquivo")
    b_ = verify_2.find('Opcées')
    c_ = verify_2.find("Localizar")
    d_ = verify_2.find('Mercedes-Benz')

    print(verify_2)
    time.sleep(5)

from pynput.mouse import Button, Controller

mouse = Controller()
mouse.move(-3000, -3000)
time.sleep(0.5)
mouse.move(600, 22)
mouse.click(Button.left)
time.sleep(0.1)
mouse.click(Button.left)

from pynput.keyboard import Key, Controller
time.sleep(4)
keyboard = Controller()
keyboard.press(Key.tab)
keyboard.type('9BM958472KB135515')
time.sleep(0.2)
keyboard.press(Key.enter)
driver.close()
time.sleep(10)
