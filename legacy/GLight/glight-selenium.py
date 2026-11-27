from os import environ as _legacy_environ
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
    input = driver.find_element(By.XPATH, '//input[@type="search"]')
    input.send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
    sleeper()
    input.send_keys(Keys.ENTER)
    sleeper()


def seccond_page():
    a = 0
    for n in range(1,71):
        products_xpath = [f'/html/body/section/div[2]/div/div/div[3]/div[3]/div[2]/wmw-list/div[1]/div[1]/div/div[{n}]/div/up-produto/div/div/div[1]/wmw-image/img' for n in range(1,21)]
        for product_xpath in products_xpath:
            a = a + 1
            if a >= 0:
                try:
                    driver.find_element(By.XPATH, product_xpath).click()
                    print(str(a))
                    sleeper()
                    colect()
                    driver.back()
                    sleeper()
                except:
                    break
        while True:
            try:
                element = driver.find_element(By.XPATH, '//*[@id="listProduto_produto-main"]/div[2]/div[1]/div[3]/button/span[1]')
                webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
                sleeper()
                break
            except:
                pass


def colect():
    try:
        name = driver.find_element(By.XPATH, '//div[@class="descricao"]//span').text
    except:
        name = ""
    try:
        table = driver.find_elements(By.XPATH, '//table[@class="table table-striped"]//tr')
        attributes = ""
        for t in table:
            name_a = t.find_elements(By.XPATH, './/td')[0].text
            value = t.find_elements(By.XPATH, './/td')[1].text
            attributes = attributes + " | " + name_a + ": " + value
            pass
        attributes = attributes[3:]
    except:
        attributes = ""
    try:
        image = driver.find_element(By.XPATH, '//*[@class="wmw-image ng-scope"]//*[@ng-show="zoom"]//img').get_attribute('ng-src')
    except:
        image = ""
    to_write = name + '\t' + attributes + '\t' + image + '\t' + driver.current_url
    with open('glight.txt', 'a', encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()
    print(to_write)


if __name__ == "__main__":
    options = Options()
    #options.headless = True
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    driver = webdriver.Chrome(options=options)
    driver.get('https://b2b.glight.com.br/')
    debug = True
    sleeper()
    start()
    input()
    seccond_page()
    driver.close()
