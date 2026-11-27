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
    xpath_elements = '//div[@class="slds-grid slds-wrap resultBlock"]'
    wait(xpath_elements)
    colect()
    for r in range(2, 293):
        if r >= 169:
            time.sleep(3)
            page = str(r)
            print("PAGINA: ", page)
            xpath_button = '//a[@data-id="' + page + '"]'
            xpath_next = '//button[@class="nextLink"]'
            while True:
                try:
                    button = driver.find_element('xpath', xpath_button)
                    driver.execute_script("arguments[0].click();", button)
                    time.sleep(3)
                    loader_check(page)
                    break
                except:
                    button = driver.find_element('xpath', xpath_button)
                    driver.execute_script("arguments[0].click();", button)
                    time.sleep(2)
            colect()

def colect():
    xpath_elements = '//div[@class="slds-grid slds-wrap resultBlock"]'
    elements = driver.find_elements('xpath', xpath_elements)
    for e in elements:
        url = 'https://shop.cummins.com/CSSNAStore/s/product/' + str(e.get_attribute('data-id')) + '/x'
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        driver.get(url)
        time.sleep(2)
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
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        print(toWrite)

def loader_check(page):
    xpath_loader = '//div[@class="loaderIcon"]'
    c = 0
    load = True
    while load == True or c >= 5:
        c = c + 1
        try:
            driver.find_element('xpath', xpath_loader)
            time.sleep(10)
        except:
            load = False

    if load == True:
        driver.refresh()
        time.sleep(5)
        xpath_button = '//a[@data-id="' + page + '"]'
        xpath_next = '//button[@class="nextLink"]'
        while True:
            try:
                driver.find_element('xpath', xpath_button).click()
                time.sleep(3)
                loader_check(page)
                break
            except:
                driver.find_element('xpath', xpath_next).click()
                time.sleep(2)

if __name__ == "__main__":

    driver = webdriver.Chrome()
    ac = ActionChains(driver)
    driver.get('https://shop.cummins.com/CSSNAStore/s/categories/a224N000007v0yaQAA/fleetguard-filters')
    try:
        produtos()
    except:
        produtos()
