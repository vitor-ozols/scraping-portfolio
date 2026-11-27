import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv
#from seleniumwire import webdriver
import gzip, brotli
from seleniumwire.utils import decode
import base64, random, re
from tabulate import tabulate

def Wait(xpath):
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


if __name__ == "__main__":

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    #options.add_argument('--no-sandbox')
    #options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)

    urls = [f'https://www.motionindustries.com/products/brands/Peer%20Bearing;pageNo={n};numItems=12' for n in range(1,265)]
    driver.execute_script("window.open('');")
    cont = 0
    for url in urls:
        driver.switch_to.window(driver.window_handles[0])
        driver.get(url)
        Wait('//p[@class="item-no ng-star-inserted"]//span[@class="heading"]')
        time.sleep(2)
        skus_list = list()
        skus_driver = driver.find_elements('xpath', '//label[@container="body"]')
        for skus_lista in skus_driver:
            skus_list.append(skus_lista.get_attribute('for').replace('compared[', '').replace("]", ""))
        driver.switch_to.window(driver.window_handles[1])
        for s in skus_list:
            cont = cont + 1
            if cont >= 230:
                driver.get('https://www.motionindustries.com/products/sku/' + s)
                time.sleep(2)
                Wait('//span[@class="mfr-name d-block base-font"]')

                try:mfr = driver.find_element('xpath', '//span[@class="mfr-name d-block base-font"]').text
                except:mfr = ""
                try:code = driver.find_element('xpath', '//span[@class="mfr-part-no d-block"]').text
                except:code = ""
                try:name = driver.find_element('xpath', '//h2[@class="d-inline base-font item-desc-text"]').text
                except:name = ""
                try:det1 = driver.find_element('xpath', '//div[@class="row info-bar ng-star-inserted"]').text
                except:det1 = ""
                det1 = str(det1).replace('MI ITEM NUMBER', "MI ITEM NUMBER: ").replace('MFR DESCRIPTION', ' | MFR DESCRIPTION: ').replace('\n',"")

                try:
                    ths = driver.find_elements('xpath', '//th[@class="breadcrumb-color attribute-border specs-header"]')
                    tds = driver.find_elements('xpath', '//td[@class="ng-star-inserted"]')
                    att = ""
                    for th, td in zip(ths, tds):
                        att = att + " | " + th.text + ": " + td.text
                    att = att[3:]
                except:
                    att = ''

                try:
                    vids = driver.find_elements('xpath', '//a[@class="row no-gutters video-tile"]')
                    video = ""
                    for vid in vids:
                        video = video + " | " + vid.get_attribute('href')
                    video = video[3:].replace('https://www.motionindustries.com/knowledge-hub/how2-solution-videos/', 'https://www.youtube.com/watch?v=')
                except:
                    video = ""

                try:img = 'https://www.motionindustries.com' + str(driver.find_element('xpath', '//div[@class="image-wrap"]//source').get_attribute('srcset'))
                except:img = ""

                toWrite = mfr + "\t" + code + '\t' + name + '\t' + det1 + '\t' + att + '\t' + img + '\t' +  video + '\t' + driver.current_url

                with open('motion_us.txt', 'a', encoding='utf-8') as txt:
                    txt.write(toWrite + '\n')
                    txt.close()

                print(cont, toWrite)
            driver.switch_to.window(driver.window_handles[0])
