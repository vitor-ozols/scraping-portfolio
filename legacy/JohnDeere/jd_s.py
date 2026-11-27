import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv

def Wait(xpath):
    t = True
    v = 0

    while t == True:
        v = v + 1
        if v >= 10:
            t = False
            break
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

if __name__ == "__main__":

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    #options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    codes = open('codes.txt', encoding='utf-8').read().split('\n')
    for code in codes:
        driver.get('https://partscatalog.deere.com/jdrc/search/type/parts/term/' + code), time.sleep(3)
        Wait('//app-search-results/div/div[1]/div/h3')
        n = int(str(driver.find_element('xpath', '//app-search-results/div/div[1]/div/h3').text).replace("Resultados (","").replace(")",""))
        app_list = driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')
        driver.find_element('xpath', '//body').click()
        while n > len(app_list):
            driver.find_element('xpath', "//body").send_keys(Keys.PAGE_DOWN), time.sleep(1)
            app_list = driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')

        applications = ""
        for app in app_list:
            applications = applications + " | " + str(app.text).replace("\n", ">>>")
        applications = applications[3:len(applications)]
        app_list[0].click()
        Wait('//span[@class="partdescriptiontext"]')
        driver.find_elements('xpath', '//span[@class="partdescriptiontext"]')[0].click()
        Wait('//canvas[@origin-clean="true"]')

        lpc = -1
        while lpc == -1:
            lp_cont = -1
            lista_pecas = driver.find_elements('xpath', '//div[@class="row partresultgroup"]')
            for lp in lista_pecas:
                lp_cont = lp_cont + 1
                lpc = str(lp.text).find(code)
                if lpc > -1:
                    break
            #if lp_cont == -1:

        time.sleep(2)
        artigo = driver.find_elements('xpath', '//h4[@class="callout"]')[lp_cont].text
        name = driver.find_elements('xpath', '//a[@class="partDesc"]')[lp_cont].text
        data = str(driver.find_elements('xpath', '//div[@class="row partresultgroup"]')[lp_cont].text)
        data = data.replace('Número de peça', 'Número de peça: ').replace('Qtde Req', 'Qtde Req: ')
        data = data.replace('Serial No.', 'Serial No.: ').replace('Comentários', 'Comentários: ')
        data = data.replace(": \n", ": ").replace("\n"," | ")
        driver.find_elements('xpath', '//a[@class="partDesc"]')[lp_cont].click()

        Wait('//a[@class="partDesc"]')

        name2 = driver.find_element('xpath', '//span[@class="partname ng-star-inserted"]').text
        code = driver.find_element('xpath', '//div[@class="partnumbertext"]').text
        data2 = str(driver.find_element('xpath', '//div[@class="partdetailcontent ng-star-inserted"]').text)
        data2 = data2.replace("Descrição", "Descrição: ").replace("Comentários", "Comentários: ").replace('\n'," | ").replace(":  | ",": ")
        data2 = data2.replace("Número de peça","Número de peça: ")
        weight = driver.find_elements('xpath', '//tr[@class="ng-star-inserted"]')[0].text

        print(artigo, name, data, data2, weight)
