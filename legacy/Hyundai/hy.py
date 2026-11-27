import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv

def Wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

def Writer(to_write):
    with open("hyundai_result.txt", 'a', encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()

if __name__ == "__main__":
    options = webdriver.ChromeOptions()
    prefs = {
        "translate_whitelists": {"en": "pt"},
        "translate": {"enabled": "true"}
    }
    options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(options=options)

    #options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    #driver = webdriver.Chrome(chrome_options=options)

    lista = open('lista.txt', encoding='utf-8').read().split('\n')

    for l in lista:

        driver.get('https://hce-part.com/search/?q=' + str(l))
        time.sleep(4)
        Wait('//a[@class="navbar-brand text-warning"]')

        try:
            driver.find_elements('xpath', '//li[@class="res_row"]//a')[0].click(), time.sleep(4)
        except:
            to_write = str(l) + " Não Encontrado"
            Writer(to_write)
            continue

        Wait('//a[@class="navbar-brand text-warning"]')

        shm = driver.find_elements('xpath', '//div[@id="showmore-button-null"]')
        for b in shm:
            b.click()
            time.sleep(2)

        mc = ""
        for n in range(1,999999):
            try:
                xpath = '//*[@id="node-content"]/div[6]/div[2]/div[1]/a['+ str(n) +']/font/font'
                mc = mc + " | " + driver.find_element('xpath', xpath).text
            except:
                break

        lm = ""
        for n in range(1, 999999):
            try:
                xpath = '//*[@id="node-content"]/div[7]/font['+ str(n) +']/font'
                lm = lm + " | " + driver.find_element('xpath', xpath).text
            except:
                break

        try:mc_text = str(driver.find_element('xpath', '//*[@id="node-content"]/div[6]/div[2]').text).replace('\n', "<br>")
        except:mc_text = ""
        try:lm_text = str(driver.find_element('xpath', '//*[@id="node-content"]/div[7]').text).replace('\n', "<br>")
        except:lm_text = ""
        try:position = driver.find_element('xpath', '//*[@id="node-content"]/div[5]/div[1]/div/div[1]/span/font/font').text
        except:position = ""
        try:image = driver.find_element('xpath', '//a[@data-lightbox="image"]').get_attribute('href')
        except:image = ""

        to_write = str(l) + '\t' + mc + '\t' + mc_text + '\t' + lm + '\t' + lm_text + '\t' + position + '\t' + image
        Writer(to_write)
