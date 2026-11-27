from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time, json, csv
from datetime import datetime
import numpy as np
from random import choice

def sleeper():
    numbers = np.arange(2, 5, 0.1)
    time.sleep(choice(numbers))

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
            sleeper()
            t = True

def start():
    wait('//input[@type="text"]')
    with open('lista_link.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")
        total = len(open('lista_link.csv').read().split('\n'))
        i = 0
        n = int(open('contador.txt', 'r', encoding="utf8").read())
        for r in reader:
            i = i + 1
            if i >= n:
                print("Linha " + str(i) + " de " + str(total) + " | " + str(datetime.now()))
                open('contador.txt', 'w', encoding="utf8").write(str(i))
                driver.find_element(By.XPATH,'//input[@type="text"]').send_keys(r[1] + " " + r[2])
                sleeper()
                driver.find_element(By.XPATH,'//input[@type="text"]').send_keys(Keys.ENTER) # press enter
                sleeper()
                wait('//a[@class="a-link-normal a-text-normal"]')
                urls = driver.find_elements(By.XPATH,'//a[@class="a-link-normal a-text-normal"]')
                x = 0
                for url in urls:
                    x += 1
                    if x <= 5:
                        url = url.get_attribute('href')
                        check = page_open(url, r[1], r[2], r[0])
                        if check == True:
                            break

def page_open(url, fab, code, sku):
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    sleeper()
    driver.get(url)
    wait('//a[@class="a-link-normal a-text-normal"]')
    content = driver.find_element(By.XPATH,'//html').text
    if code in content and fab in content:
        collect(fab, code, sku)
        check = True
    else:
        check = False
        pass
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    sleeper()
    driver.find_element(By.XPATH,'//input[@type="text"]').clear()
    return check

def collect(fab, code, sku):
    try:
        name = driver.find_element(By.XPATH,'//span[@id="productTitle"]').text
    except:
        name = ""
    try:
        desc = str(
            driver.find_element(By.XPATH,'//ul[@class="a-unordered-list a-vertical a-spacing-mini"]').text).replace(
            '\n', "<br>")
    except:
        desc = ""
    try:
        desc2 = str(driver.find_element(By.XPATH,'//div[@id="productDescription"]').text).replace('\n', '<br>')
    except:
        desc2 = ""
    try:
        att_name = driver.find_elements(By.XPATH,'//th[@class="a-color-secondary a-size-base prodDetSectionEntry"]')
    except:
        att_name = ""
    try:
        att_value = driver.find_elements(By.XPATH,'//td[@class="a-size-base prodDetAttrValue"]')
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

    driver.find_element(By.XPATH,'//div[@id="imgTagWrapperId"]').click()  # clica na imagem para abrir a janela
    wait('//img[@class="fullscreen"]')

    while True:
        try:
            imgs_clicker = driver.find_elements(By.XPATH,
                '//div[@class="ivRow"]//div[@class="ivThumbImage"]')  # clica na imagem com zoom
            imagens = ""
            for imgs in imgs_clicker:  # for na lista das imagens, clicando uma a uma e pegando com resolução max
                imgs.click()
                sleeper()
                imagem = driver.find_element(By.XPATH,'//img[@class="fullscreen"]').get_attribute('src')
                imagens = imagens + " | " + imagem
            imagens = imagens[3:]
            break
        except:
            try:
                wait('//img[@class="fullscreen"]')
                imagens = driver.find_element(By.XPATH,'//img[@class="fullscreen"]').get_attribute('src')
                break
            except:
                pass

    driver.find_element(By.XPATH,'//button[@class=" a-button-close a-declarative a-button-top-right"]').click()
    sleeper()
    driver.find_element(By.XPATH,'//input[@type="text"]').clear()  # limpa barra de busca para o proximo for
    sleeper()
    with open('amazon_mundial.txt', 'a', encoding='utf-8') as txt:
        txt.write(name + '\t' + desc + '\t' + desc2 + '\t' + atributos + '\t' + imagens + '\t' + driver.current_url + '\t' + fab  + '\t' + code + '\t' + sku + '\n')
        txt.close()
    print(name + '\t' + desc + '\t' + desc2 + '\t' + atributos + '\t' + imagens + '\t' + driver.current_url + '\t' + fab  + '\t' + code + '\t' + sku)

if __name__ == "__main__":
    options = Options()
    #options.headless = True
    options.add_argument("user-data-dir=C:\\Users\\example-user\\AppData\\Local\\Google\\Chrome\\User Data\\Profile2")
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    driver = webdriver.Chrome(options=options)
    driver.get('https://www.amazon.com.br/')
    while True:
        try:
            start()
            break
        except:
            try:
                driver.close()
                time.sleep(30)
                driver = webdriver.Chrome(options=options)
                driver.get('https://www.amazon.com/')
            except:
                pass
