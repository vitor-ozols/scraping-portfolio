from os import environ as _legacy_environ
import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time

def wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, xpath)))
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

def checker():
    xpath_href = '//tbody[@id="parts-table"]//a'
    xpath_none = '//tbody[@id="parts-table"]//*[contains(text(),"A pesquisa não encontrou nenhum resultado correspondente.")]'
    t = True
    check = None
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_href)))
            check = True
            t = False
        except:
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_none)))
                check = False
                t = False
            except:
                t = True
    return check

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

def search():
    codes = open('codes.txt', encoding='utf-8').read().split('\n')
    i = 0
    for code in codes:
        i = i + 1
        if i >= 0:
            xpath_input = '//form[@class="input-group float-left"]//input[@type="text"]'
            driver.find_element('xpath', xpath_input).send_keys(code)
            time.sleep(0.5)
            driver.find_element('xpath', xpath_input).send_keys(Keys.ENTER)
            check = checker()
            if check == True:
                xpath_url = '//tbody[@id="parts-table"]//a'
                driver.find_element('xpath', xpath_url).click()
                time.sleep(3)
                colect()
                driver.find_element('xpath', '//a[@href="/Catalogs"]').click()
                time.sleep(2)
                wait(xpath_input)
                print(str(i))
            else:
                driver.find_element('xpath', '//a[@href="/Catalogs"]').click()
                time.sleep(2)
                wait(xpath_input)


def colect():
    wait('//img[@id="imagemPeca"]')
    image = str(driver.find_element('xpath', '//img[@id="imagemPeca"]').get_attribute('style'))
    image = image[image.find("(")+2: image.find(")")-1]
    code = driver.find_element('xpath', '//input[@id="Codigo"]').get_attribute('value')
    name = driver.find_element('xpath', '//input[@id="Nome"]').get_attribute('value')
    rev = driver.find_element('xpath', '//input[@id="Revisao"]').get_attribute('value')
    model = driver.find_element('xpath', '//input[@id="Modelo"]').get_attribute('value')
    serie = driver.find_element('xpath', '//input[@id="Serie"]').get_attribute('value')
    manufacturer = driver.find_element('xpath', '//input[@id="Supplier_Nome"]').get_attribute('value')
    serial_number = driver.find_element('xpath', '//textarea[@id="SerialNumbersId"]').text
    features = driver.find_element('xpath', '//textarea[@id="Especificacoes"]').text
    value = driver.find_element('xpath', '//input[@id="Valor"]').get_attribute('value')
    driver.find_element('xpath', '//a[@href="#tabAplicacao"]').click()
    time.sleep(3)
    aplications = check_app()
    to_write = manufacturer + '\t' + code + '\t' + name + '\t' + rev + '\t' + model + '\t' + serie + '\t' + serial_number + '\t' + features + '\t' + value + '\t' + image + '\t' + aplications + '\t' + driver.current_url
    with open('ext_gts.txt','a', encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()

    print(to_write)

def check_app():
    xpath_tabela = '//table[@id="tableApplications"]'
    wait_no_refresh(xpath_tabela)

    df = app_table()
    while True:
        try:
            driver.find_element('xpath', '//a[@rel="next"]').click()
            time.sleep(3)
            wait_no_refresh(xpath_tabela)
            df2 = app_table()
            df = pd.concat([df, df2])
        except:
            break
    applications = str(df.values.tolist())
    return applications

def app_table():
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    div = soup.select_one("table#tableApplications")
    table = pd.read_html(str(div), header=None)
    table = table[0].iloc[:-1]
    table = table.iloc[:,1:]
    table.columns = range(table.shape[1])
    return table

if __name__ == "__main__":

    driver = webdriver.Chrome()
    start()
    search()
