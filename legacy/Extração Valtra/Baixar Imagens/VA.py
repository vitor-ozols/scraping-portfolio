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

def Wait(xpath):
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


def baixar_img_tec(url, name):
    # baixar imagem técnica

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

    pasta_arq_img_sem_bolinha = r'C:\Users\example-user\Desktop\Somov\Imagens_3' + '\\'

    try:

        #name_req = url.split('/')[-1] + '.png'
        cookies = driver.get_cookies()
        # s = requests.Session()
        SendCookies = {}
        for cookie in cookies:
            SendCookies[cookie['name']] = cookie['value']
        filename = Path(pasta_arq_img_sem_bolinha + name + '.png')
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



if __name__ == "__main__":

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)

    driver.get("https://portal.example.invalid/web/sadp")

    mail, password = _legacy_environ['LEGACY_MAIL'], _legacy_environ['LEGACY_PASSWORD']
    xp_mail, xp_pass, xp_enter = '//input[@id="idToken1"]', '//input[@id="idToken2"]', '//input[@id="loginButton_0"]'

    Wait(xp_mail)
    driver.find_element('xpath', xp_mail).send_keys(mail), time.sleep(0.5)
    driver.find_element('xpath', xp_pass).send_keys(password), time.sleep(0.5)
    driver.find_element('xpath', xp_enter).click(), time.sleep(5)

    xp_red1 = '//span[contains(text(), "epsilon1")]'
    Wait(xp_red1)
    driver.find_element('xpath', xp_red1).click(), time.sleep(30)
    driver.switch_to.window(driver.window_handles[1])


    with open('list.txt', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")

        for r in reader:

            baixar_img_tec(r[1],r[0])
            print(r[1], r[0])
