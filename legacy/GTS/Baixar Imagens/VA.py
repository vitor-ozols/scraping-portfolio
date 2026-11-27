from os import environ as _legacy_environ
import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, requests, urllib, csv
from pathlib import Path

def wait(xpath):
    t = True
    ccc = 0
    while t == True:
        ccc = ccc + 1
        if ccc >= 10:
            t = False
            break
        try:
            print('Tentativa: ' + str(ccc))
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

def wait_no_refresh(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            time.sleep(3)
            t = True

def wait_cookie():
    xpath = '//button[@id="btnAgreeCookie"]'
    t = True
    c = 0
    while t == True or c >= 5:
        try:
            c = c + 1
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            driver.find_element('xpath', xpath).click()
            t = False
        except:
            time.sleep(3)
            t = True

def baixar_img_tec(url, name):
    # baixar imagem técnica

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

    pasta_arq_img_sem_bolinha = r'D:\Python\GTS\download' + '\\'

    try:

        #name_req = url.split('/')[-1] + '.png'
        cookies = driver.get_cookies()
        # s = requests.Session()
        SendCookies = {}
        for cookie in cookies:
            SendCookies[cookie['name']] = cookie['value']
        filename = Path(pasta_arq_img_sem_bolinha + name)
        try:
            response = requests.get(url, headers=headers, cookies=SendCookies)
            filename.write_bytes(response.content)
        except:
            urllib.request.urlretrieve(url, pasta_arq_img_sem_bolinha + name + '.png')
            # print('Realizado por urllib.request.urlretrieve ' + str(data['linkimage']))
            pass
    except:
        print('ERRO', name, url)
        pass

def start():
    driver.get('https://siscatec.com/login'), time.sleep(3)
    user = _legacy_environ['LEGACY_USER']
    password = _legacy_environ['LEGACY_PASSWORD']
    wait('//select[@id="Empresa"]//option[@value="12"]')
    driver.find_element('xpath', '//select[@id="Empresa"]//option[@value="12"]').click()
    time.sleep(0.5)
    driver.find_element('xpath', '//input[@placeholder="Usuário"]').send_keys(user)
    time.sleep(0.5)
    driver.find_element('xpath', '//input[@placeholder="Senha"]').send_keys(password)
    time.sleep(0.5)
    driver.find_element('xpath', '//input[@type="submit"]').click()
    time.sleep(4)
    wait_cookie()
    wait('//form[@class="input-group float-left"]//input[@type="text"]')

if __name__ == "__main__":

    driver = webdriver.Chrome()
    start()
    with open('list.txt', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")

        for r in reader:

            baixar_img_tec(r[1],r[0])
            print(r[1], r[0])
