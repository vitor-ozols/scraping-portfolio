import time
import requests, json
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import numpy as np
from random import choice

def sleeper():
    numbers = np.arange(2, 5, 0.1)
    time.sleep(choice(numbers))

def leroymerlin(driver, ean, file):
    obs = "Site sem Part Code"
    sleeper()
    try:
        brand = driver.find_element(By.XPATH, '//span[@itemprop="brand"]').get_attribute('content')
    except:
        brand = ""
    part_code = ""
    category = ""
    try:
        ean_site = driver.find_element(By.XPATH, '//span[@itemprop="mpn"]').get_attribute('content')
    except:
        ean_site = ""
    try:
        name = driver.find_element(By.XPATH, '//span[@data-component="rich-relevance/product-tracking"]').get_attribute('data-product-name')
    except:
        name = ""
    try:
        desc_1 = str(driver.find_elements(By.XPATH, '//div[@class="product-description-collapse"]')[0].text).replace(
            '\n', "<br>")
    except:
        desc_1 = ""
    try:
        desc_2 = str(driver.find_element(By.XPATH, '//div[@class="description-container modular-content-raw"]').text).replace('\n', "<br>")
    except:
        desc_2 = ""
    desc = "Descrição 1: " + desc_1 + " | Descrição 2: " + desc_2

    try:
        att_names = driver.find_elements(By.XPATH, '//div[@name="caracteristicas-tecnicas"]//th')
        att_values = driver.find_elements(By.XPATH, '//div[@name="caracteristicas-tecnicas"]//td')
        attributes = ""
        for att_name, att_value in zip(att_names, att_values):
            attributes = attributes + " | " + att_name.text + ": " + att_value.text
        attributes = attributes[3:]
    except:
        attributes = ""

    try:
        images = ""
        for image in json.loads(driver.find_element(By.XPATH,
                                                    '//div[@data-scroll="photos"]//div[@data-product-images-carousel=""]').get_attribute(
                'data-items')):
            images = images + " | " + image['zoomUrl']
        images = images[3:]
    except:
        images = ""

    to_write = brand + '\t' + part_code + '\t' + name + '\t' + desc + '\t' + attributes + '\t' + category + '\t' + images + '\t' + ean_site + '\t' + ean + '\t' + driver.current_url + '\t' + "Leroy Merlin" + '\t' + obs
    with open(file, 'a', encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()
    n = str(open('contador.txt', 'r', encoding="utf8").read())
    print('Registrado o Produto ' + n + ' com EAN: ' + ean + " | Loja Leroy Merlin")
