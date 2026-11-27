from os import environ as _legacy_environ
import pandas as pd
from seleniumwire import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json
from seleniumwire.utils import decode


def wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

def start():
    driver.get('http://192.0.2.1:8889/portal/home'), time.sleep(3)
    user = _legacy_environ['LEGACY_USER']
    password = _legacy_environ['LEGACY_PASSWORD']
    wait('//input[@id="username"]')
    driver.find_element('xpath', '//input[@id="username"]').send_keys(user)
    time.sleep(0.5)
    driver.find_element('xpath', '//input[@id="password"]').send_keys(password)
    time.sleep(0.5)
    driver.find_element('xpath', '//input[@id="submitLogin"]').click()
    time.sleep(3)
    wait('//h3//span[contains(., "Consulta de Produto")]')
    driver.find_element('xpath', '//h3//span[contains(., "Consulta de Produto")]').click()
    time.sleep(2)
    wait('//iframe[@id="workflowView-cardViewer"]')

def search():
    codes  = open('codes.txt', encoding='utf-8').read().split('\n')
    iframe1 = '//iframe[@id="workflowView-cardViewer"]'
    inputCode = '//input[@name="orcProdCod"]'
    driver.switch_to.frame(driver.find_element('xpath', iframe1))
    cont = 0
    for code in codes:
        cont = cont + 1
        if cont >= 1:
            driver.find_element('xpath', inputCode).send_keys(code)
            time.sleep(0.5)
            driver.find_element('xpath', inputCode).send_keys(Keys.ENTER)
            time.sleep(5)
            driver_req()
            driver.find_element('xpath', inputCode).clear()
            print(str(cont))
        else:
            pass

def driver_req():
    try:
        for dr in driver.requests:
            if str(dr).find('/api/public/ecm/dataset/search?datasetId=dsConsultaProduto') > -1:
                body = decode(dr.response.body, dr.response.headers.get('Content-Encoding', 'identity'))
                with open('scraping_gts.txt', 'a', encoding='utf-8') as txt:
                    txt.write(str(body) + '\n')
                    txt.close()
                del driver.requests
                break
            else:
                pass
    except:
        del driver.requests
        driver.refresh()
        time.sleep(5)



def colect():

    code = driver.find_element('xpath', '//*[@id="orcProdCod"]').text
    old_code = driver.find_element('xpath', '//*[@id="orcProdCodAntigo"]').text
    name = driver.find_element('xpath', '//*[@id="orcProdDesc"]').text
    unit = driver.find_element('xpath', '//*[@id="orcProdEmbalagem"]').text
    unit_weight = driver.find_element('xpath', '//*[@id="orcProdPesoUnit"]').text
    curve = driver.find_element('xpath', '//*[@id="orcProdCurvaABC"]').text
    ncm = driver.find_element('xpath', '//*[@id="orcProdNCM"]').text
    toWrite = code + '\t' + old_code + '\t' + name + '\t' + unit + '\t' + unit_weight + '\t' + curve + '\t' + ncm
    print(toWrite)
    with open('scraping_gts.txt','a', encoding='utf-8') as txt:
        txt.write(toWrite + '\n')
        txt.close()


if __name__ == "__main__":

    driver = webdriver.Chrome()
    start()
    search()
    driver.close()
