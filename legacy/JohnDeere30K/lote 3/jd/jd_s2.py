import pandas as pd
#from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv
from seleniumwire import webdriver
import gzip, brotli
from seleniumwire.utils import decode
import base64, random, re
from tabulate import tabulate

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

def special_wait():
    xpath_fail = '//h4[contains(.,"Nenhum resultado encontrado")]'
    xpath_sucess = '//h3[contains(.,"Resultados (")]'
    while True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_fail)))
            check = False
            break
        except:
            pass
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath_sucess)))
            check = True
            break
        except:
            pass
    return check

def goback():

    del driver.requests
    driver.back()
    time.sleep(4)
    driver.back()
    Wait('//a[@class="ng-star-inserted"]')
    li = len(driver.find_elements('xpath', '//a[@class="ng-star-inserted"]'))
    try:number = random.choice(range(0, li-1))
    except:number = 0
    try:driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')[int(number)].click()
    except:driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')[0].click()

    Wait('//span[@class="partdescriptiontext"]')

    li2 = len(driver.find_elements('xpath', '//span[@class="partdescriptiontext"]'))
    try:number2 = random.choice(range(0, li2 - 1))
    except:number2 = 0
    try:driver.find_elements('xpath', '//span[@class="partdescriptiontext"]')[int(number2)].click()
    except:driver.find_elements('xpath', '//span[@class="partdescriptiontext"]')[0].click()
    time.sleep(5)
    Wait('//canvas[@origin-clean="true"]')

def starter():

    produto = True
    Wait('//app-search-results/div/div[1]/div/h3')
    n = int(str(driver.find_element('xpath', '//app-search-results/div/div[1]/div/h3').text).replace("Resultados (","").replace(")",""))
    app_list = driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')
    driver.find_element('xpath', '//body').click()
    ver = 0
    while n > len(app_list):
        ver = ver + 1
        driver.find_element('xpath', "//body").send_keys(Keys.PAGE_DOWN), time.sleep(0.5)
        app_list = driver.find_elements('xpath', '//a[@class="ng-star-inserted"]')
        if ver >= 10 and len(app_list) <= 1:
            produto = False
            break
    if produto == True:
        applications = ""
        for app in app_list:
            applications = applications + " | " + str(app.text).replace("\n", ">>>")
        applications = applications[3:len(applications)]
        app_list[0].click()
        Wait('//span[@class="partdescriptiontext"]')
        driver.find_elements('xpath', '//span[@class="partdescriptiontext"]')[0].click()
        time.sleep(5)
        Wait('//canvas[@origin-clean="true"]')
        with open('app.txt', 'a', encoding='utf-8') as txt:
            txt.write(code + '\t' + applications + '\n')
            txt.close()

    return produto

def for_request():

    c1, c2 = False, False

    while c1 == False and c2 == False:

        for request in driver.requests:
            debug = True
            if request.url == 'https://partscatalog.deere.com/jdrc-services/v1/integration/parts':
                body_parts = decode(request.response.body, request.response.headers.get('Content-Encoding', 'identity'))
                body_parts_json = json.loads(body_parts)
                c1 = True

            elif request.url == 'https://partscatalog.deere.com/jdrc-services/v1/sidebyside/sidebysidePage':
                body = decode(request.response.body, request.response.headers.get('Content-Encoding', 'identity'))
                body_json = json.loads(body)
                body_xml = str(body_json['callout'])
                body_xml_list = ' '.join(body_xml[body_xml.find('<callout label='):body_xml.find('</callouts>')].split())
                body_xml_list = body_xml_list.replace('</point>', "").replace('\n', "").replace('\t', "")
                body_xml_list = body_xml_list.replace('<callout label="', "")
                body_xml_list = body_xml_list.replace('"><point', "|point").replace('"> <', "|").replace('"><',"|")
                body_xml_list = body_xml_list.replace('|/callout>','</callout>')

                body_xml_list = body_xml_list.split('</callout>')
                df1 = pd.DataFrame(body_xml_list)
                df1 = df1[0].str.split("|", expand=True)
                df1 = df1.drop_duplicates()
                df1 = df1.sort_values(by=[0])
                #df1[0] = pd.to_numeric(df1[0], errors='ignore', downcast='integer')
                df1 = df1.rename(columns={0: "calloutLabel"})
                df1['calloutLabel'] = df1['calloutLabel'].str.strip()
                df1 = df1.dropna()
                df1['calloutLabel'] = df1['calloutLabel'].astype(str)
                c2 = True
    return df1, body_parts_json, body_json

def url_site(code, driver):
    driver.get('https://www.deere.com.br/pt/pe%C3%A7as-e-servi%C3%A7os/pe%C3%A7as/')
    time.sleep(3)
    xpath_drop = '//span[@name="model"]'
    xpath_parts = '//a[@name="parts"]'
    xpath_input = '//input[@title="Search Parts"]'
    Wait(xpath_drop)
    driver.find_element(By.XPATH, xpath_drop).click()
    time.sleep(1)
    Wait(xpath_parts)
    driver.find_element(By.XPATH, xpath_parts).click()
    time.sleep(1)
    driver.find_element(By.XPATH, xpath_input).send_keys(code)
    time.sleep(1)
    driver.find_element(By.XPATH, xpath_input).send_keys(Keys.ENTER)
    time.sleep(5)
    driver.switch_to.window(driver.window_handles[1])
    time.sleep(5)
    checker = special_wait()
    time.sleep(2)
    if checker == False:
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
        time.sleep(2)
    return checker

if __name__ == "__main__":

    out = r'Imagens' + '\\'

    nome_arquivo = "resultado_ultimo_nivel_JohnDeere.txt"

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    #options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    codes = open('codes.txt', encoding='utf-8').read().split('\n')
    i = 0
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    for code in codes:
        i = i + 1
        code = code.replace(' ',"")
        if "/" in code:
            code = code[0:code.find('/')]

        if i >= n:

            open('contador.txt', 'w', encoding="utf8").write(str(i))
            check = url_site(code, driver)

            if check == False:
                continue
            else:
                produto = starter()

            if produto == True:
                df1, body_parts_json, body_json = for_request()
                go = 0
                while df1.empty or go >=10 or df1.shape == (1,1):
                    goback()
                    go = go + 1
                    df1, body_parts_json, body_json = for_request()

                if go >= 10:
                    continue

                image = body_json['image']
                image_name = str(body_json['id']) + ".png"

                df2 = pd.DataFrame({
                                       'Id':[],
                                       'partID':[],
                                       'partNumber':[],
                                       'partDescription':[],
                                       'displayPartNumber':[],
                                       'calloutLabel':[],
                                       'quantity':[],
                                       'remarks':[]
                                   })


                for data in body_json['partItems']:

                    df2 = df2.append({
                        'IdDesenho': body_json['id'],
                        'Id': data['id'],
                        'partID': data['partID'],
                        'partNumber': data['partNumber'],
                        'partDescription': data['partDescription'],
                        'displayPartNumber': data['displayPartNumber'],
                        'calloutLabel': data['calloutLabel'],
                        'quantity': data['quantity'],
                        'remarks': data['remarks'],
                        'extraColumns': data['extraColumns']
                    }, ignore_index=True).astype(str)

                df2['calloutLabel'] = df2['calloutLabel'].astype(str)

                df3 = pd.DataFrame({
                                       'partNumber':[],
                                       'ingDesc':[],
                                       'packageLength':[],
                                       'packageWeight':[]
                                   })

                for data in body_parts_json:
                    try:
                        df3 = df3.append({
                                           'partNumber':data['partBasicInfo']['partNumber'],
                                           'ingDesc':data['partBasicInfo']['partDescription'],
                                           'packageLength':data['partShippingInfo']['packageLength'],
                                           'packageWeight':data['partShippingInfo']['packageWeight']
                                       }, ignore_index=True).astype(str)
                    except:
                        pass

                df23 = pd.merge(df2,df3, on='partNumber')
                df_final = df1.merge(df23, on="calloutLabel")
                df_final.to_csv("extracao_john.csv", mode='a', sep='\t')
                del driver.requests

                with open(out + image_name, "wb") as fh:
                    fh.write(base64.b64decode(image))
                    fh.close()

                print(str(i), code)
                print(tabulate(df_final))
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
