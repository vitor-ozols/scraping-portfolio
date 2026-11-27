from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time, csv, sys
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


options = webdriver.ChromeOptions()
options.add_argument("user-data-dir=C:\\Users\\example-user\\AppData\\Local\\Google\\Chrome\\User Data\\Profile2") #Path to your chrome profile
driver = webdriver.Chrome(options=options)
driver.get('https://www.ifood.com.br/')

input()

rest = driver.find_elements('xpath', '//li[@class="restaurants-list__item-wrapper"]')

for rr in rest:

    rr.click()
    time.sleep(5)
    nome = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[1]/header[2]/div[1]/div/div[1]/h1').text
