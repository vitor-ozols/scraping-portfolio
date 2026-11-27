import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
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

def produtos():
    codes = open('codes.txt',encoding='utf-8').read().split('\n')
    for code in codes:
        url = 'https://shop.cummins.com/CSSNAStore/s/search?searchText=' + str(code) + '&store=US'
        driver.get(url)
        wait('//body')
        check = checker()
        if check == True:
            driver.find_element('xpath', '//div[@class="image-container"]').click()
            time.sleep(3)
            colect()

def checker():
    xpath_ok = '//div[@class="image-container"]'
    xpath_not_ok = "//div[@class='h5'][contains(.,'We’re Sorry!')]"
    while True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_ok)))
            check = True
            break
        except:
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_not_ok)))
                check = False
                break
            except:
                pass
    return check

def colect():

    xpath_image = '//div[@data-role="imagemagnifier"]//div[@class="image-container"]//img'
    xpath_name = '//h1[@class="dWindow"]'
    xpath_desc = '//div[@class="prodOverview"]'
    xpath_esp = '//div[@class="slds-col"]'
    wait(xpath_image)
    try:
        name = str(driver.find_element('xpath', xpath_name).text).replace('\n'," ")
    except:
        name = ""
    try:
        desc = str(driver.find_element('xpath', xpath_desc).text).replace('\n'," ")
    except:
        desc = ""
    try:
        image = driver.find_element('xpath', xpath_image).get_attribute('src')
    except:
        image = ""
    try:
        especifications = ""
        for esp in driver.find_elements('xpath', xpath_esp):
            especifications = especifications + " | " + str(esp.text).replace("\n", "")
    except:
        especifications = ""

    toWrite = name + '\t' + desc + '\t' + especifications + '\t' + image + '\t' + driver.current_url
    with open('fleetshop.txt','a', encoding='utf-8') as txt:
        txt.write(toWrite + '\n')
        txt.close()
    print(toWrite)

if __name__ == "__main__":

    driver = webdriver.Chrome()
    driver.get('https://shop.cummins.com/')
    produtos()
    driver.close()
