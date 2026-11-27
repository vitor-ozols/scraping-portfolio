import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, math, os, shutil

def wait(xpath, url):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.get(url)
            time.sleep(3)
            t = True

def att_colect(url):

    time.sleep(3)
    wait('//table[@class="partInfoTable"]', url)
    try:
        code_page = driver.find_element('xpath', '//div[@class="partNumberFont"]').text
    except:
        code_page = ""
    try:
        name = driver.find_element('xpath', '//span[@class="partNumberFont_partType"]').text
    except:
        name = ""
    try:
        att_names = driver.find_elements('xpath', '//td[@width="40%"]')
        att_values = driver.find_elements('xpath', '//td[@width="60%"]')
        attributes = ""
        for an, av in zip(att_names, att_values):
            attributes = attributes + ' | ' + an.text + ": " + av.text
        attributes = attributes[3:]
    except:
        attributes = ""
    try:
        image = driver.find_element('xpath', '//*[@id="mycell"]/div[3]/div/img').get_attribute('src')
    except:
        image = ""

    toWrite = str(code_page + '\t' + name + '\t' + attributes + '\t' + image + '\t' + driver.current_url).replace('\n',"")

    with open ('txt.txt','a', encoding='utf-8') as txt:
        txt.write(toWrite + '\n')
        txt.close()

if __name__ == "__main__":

    driver = webdriver.Chrome()
    urls = open('urls.txt', encoding='utf-8').read().split('\n')
    a = 0
    for url in urls:
        a = a + 1
        if a >= 50:
            driver.get(url)
            att_colect(url)
