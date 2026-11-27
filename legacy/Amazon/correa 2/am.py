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
            try:
                open('contador.txt', 'w', encoding="utf8").write(str(i))

                driver.find_element(By.XPATH, '//input[@type="text"]').send_keys(ean) # digita ean
                time.sleep(0.5)
                driver.find_element(By.XPATH, '//input[@type="text"]').send_keys(Keys.ENTER) # press enter
                time.sleep(3)
                #wait('//a[@class="a-link-normal a-text-normal"]') # esperar carrregar o primeiro produto
                try:
                    driver.find_elements(By.XPATH, '//h2//a[@class="a-link-normal a-text-normal"]')[0].click() # pega o primeiro produto da lista encontrada e clica
                    time.sleep(3)
                except:
                    driver.find_element(By.XPATH, '//input[@type="text"]').clear()
                    # continue caso não encontre produtos com o EAN
                    continue

                try:
                    name = driver.find_element(By.XPATH, '//span[@id="productTitle"]').text
                except:
                    name = ""
                try:
                    desc = str(driver.find_element(By.XPATH, '//ul[@class="a-unordered-list a-vertical a-spacing-mini"]').text).replace('\n',"<br>")
                except:
                    desc = ""
                try:
                    desc2 = str(driver.find_element(By.XPATH, '//div[@id="productDescription"]').text).replace('\n','<br>')
                except:
                    desc2 = ""
                try:
                    att_name = driver.find_element(By.XPATH, '//th[@class="a-color-secondary a-size-base prodDetSectionEntry"]')
                except:
                    att_name = ""
                try:
                    att_value = driver.find_element(By.XPATH, '//td[@class="a-size-base prodDetAttrValue"]')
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

                try:
                    driver.find_element(By.XPATH, '//div[@id="imgTagWrapperId"]').click() # clica na imagem para abrir a janela
                    wait('//img[@class="fullscreen"]')

                    while True:
                        try:
                            imgs_clicker = driver.find_elements(By.XPATH, '//div[@class="ivRow"]//div[@class="ivThumbImage"]') # clica na imagem com zoom
                            imagens = ""
                            for imgs in imgs_clicker: # for na lista das imagens, clicando uma a uma e pegando com resolução max
                                imgs.click()
                                time.sleep(1.5)
                                imagem = driver.find_element(By.XPATH, '//img[@class="fullscreen"]').get_attribute('src')
                                imagens = imagens + " | " + imagem
                            imagens = imagens[3:]
                            break
                        except:
                            try:
                                wait('//img[@class="fullscreen"]')
                                imagens = driver.find_element(By.XPATH, '//img[@class="fullscreen"]').get_attribute('src')
                                break
                            except:
                                pass
                except:
                    images = driver.find_element(By.XPATH, '//div[@id="imgTagWrapperId"]//img').get_attribute('src')

                driver.find_element(By.XPATH, '//button[@class=" a-button-close a-declarative a-button-top-right"]').click()
                time.sleep(1)
                driver.find_element(By.XPATH, '//input[@type="text"]').clear() # limpa barra de busca para o proximo for
                time.sleep(1)

                with open('amazon_mundial.txt', 'a', encoding='utf-8') as txt:
                    txt.write(name + '\t' + desc + '\t' + desc2 + '\t' + atributos + '\t' + imagens + '\t' + driver.current_url + '\t' + ean + '\n')
                    txt.close()

                print(str(i) + "\t" + name + '\t' + desc + '\t' + desc2 + '\t' + atributos + '\t' + imagens + '\t' + driver.current_url + '\t' + ean)
            except:
                pass
'''
Shrek abençõe.
'''
