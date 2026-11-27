import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import pandas as pd
import numpy as np
from random import choice

def sleeper():
    numbers = np.arange(2, 5, 0.1)
    time.sleep(choice(numbers))

def casa_e_construcao(driver, ean, file):
    obs = 'Limpar Urls de Imagens | Site sem Part Code'
    sleeper()
    if 'produto-indisponivel' not in driver.current_url:
        try:
            name = driver.find_element(By.XPATH, '//h1[@itemprop="name"]').text
        except:
            name = ""
        try:
            brand = driver.find_element(By.XPATH, '//h2[@itemprop="brand"]').text
        except:
            brand = ""
        try:
            desc = str(driver.find_element(By.XPATH, '//div[@itemprop="description"]').text).replace('\n', "<br>")
        except:
            desc = ""
        part_code = ""
        try:
            category = str(driver.find_element(By.XPATH, '//ol[@class="breadcrumb breadcrumbSmall"]').text).replace('\n'," > ")
        except:
            category = ""
        df_att = pd.read_html(driver.find_element(By.XPATH, '//div[@class="tech-specs"]').get_attribute('innerHTML'))[0]
        attributes = str((df_att[0] + ": " + df_att[1]).tolist())
        try:
            ean_site = driver.find_element(By.XPATH, '//meta[@itemprop="gtin"]').get_attribute('content')
        except:
            ean_site = ""
        #imagens
        try:
            driver.find_element(By.XPATH, '//div[@class="zoomContainer"]').click()
            sleeper()
            images = ""
            for clicks in driver.find_elements(By.XPATH, '//ul[@class="modal-list-product"]//li'):
                clicks.click()
                sleeper()
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//div[@class="zoom-2"]')))
                images = images + " | " + driver.find_element(By.XPATH, '//div[@class="zoom-2"]').get_attribute('style')
            images = images[3:]
        except:
            images = ""
        to_write = brand + '\t' + part_code + '\t' + name + '\t' + desc + '\t' + attributes + '\t' + category + '\t' + images + '\t' + ean_site + '\t' + ean + '\t' + driver.current_url + "\t" + "Telha Norte" + '\t' + obs
        with open(file, 'a', encoding='utf-8') as txt:
            txt.write(to_write + '\n')
            txt.close()
        n = str(open('contador.txt', 'r', encoding="utf8").read())
        print('Registrado o Produto ' + n + ' com EAN: ' + ean + " | Loja C & C Casa e Construção")
