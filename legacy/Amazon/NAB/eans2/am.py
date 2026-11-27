from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time, json, csv

def wait(xpath):
    t = True
    v = 0

    while t == True:
        v = v + 1
        if v >= 5:
            t = False
            break
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

if __name__ == "__main__": # boa pratica

    options = Options()
    #options.headless = True
    driver = webdriver.Chrome(options=options)

    driver.get('https://www.amazon.com.br/')
    wait('//input[@type="text"]') # input para fazer as buscas, função wait para não depender somente de time.sleep

    lista = open('eans.txt', encoding='utf-8').read().split('\n') # transformar quebra de linha do arquivo txe em lista
    i = 0
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    for ean in lista:
        i = i + 1
        if i >= n:
            driver.get(ean)
            time.sleep(3)
            wait('//input[@type="text"]')
            try:
                att_name = driver.find_elements(By.XPATH, '//th[@class="a-color-secondary a-size-base prodDetSectionEntry"]')
            except:
                att_name = ""
            try:
                att_value = driver.find_elements(By.XPATH, '//td[@class="a-size-base prodDetAttrValue"]')
            except:
                att_value = ""

            try:
                atributos = ""
                for a_name, a_value in zip(att_name, att_value):
                    att = a_name.text + ": " + a_value.text
                    atributos = atributos + " | " + att

                atributos = atributos[3:]
            except:
                atributos = ""

            with open('atributos.txt','a', encoding='utf-8') as txt:
                txt.write(ean + '\t' + atributos + '\n')
                txt.close()

            print(ean + '\t' + atributos)
