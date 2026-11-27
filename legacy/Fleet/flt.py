import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, math, os, shutil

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

def wait_table():
    xpath_ok = '//td[@header-name="Nº da peça Fleetguard"]//a'
    xpath_not_ok = "//div[@class='DescDiv']//*[contains(text(),'Este produto não é actualmente')]"
    while True:
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpath_ok)))
            check = True
            break
        except:
            try:
                WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpath_not_ok)))
                check = False
                break
            except:
                pass
    return check

def start():
    codes = open('codes.txt', encoding='utf-8').read().split('\n')
    driver.get('https://catalog.cumminsfiltration.com/catalog/CatalogSearch.do?_locale=pt&menuclick=yes')
    xpath_input = '//input[@id="GSAText"]'
    wait('//input[@id="GSAText"]')
    for code in codes:
        driver.find_element('xpath', xpath_input).send_keys(code)
        time.sleep(0.5)
        driver.find_element('xpath', '//input[@id="googleSearchText"]').click()
        time.sleep(3)
        check = wait_table()
        if check == True:
            colect(code)
            time.sleep(1)
            driver.find_element('xpath', xpath_input).clear()
            pass
        else:
            driver.find_element('xpath', xpath_input).clear()

def colect(code):
    applications_download(code)
    driver.find_element('xpath', '//*[@id="tab3_cross"]/span').click()
    time.sleep(3)
    url = driver.find_element('xpath', '//td[@header-name="Nº da peça Fleetguard"]//a').get_attribute('href')
    att_colect(url, code)
    pass

def att_colect(url, code):
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    driver.get(url)
    time.sleep(3)
    wait('//table[@class="partInfoTable"]')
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
            attributes = attributes.text + ' | ' + an + ": " + av.text
        attributes = attributes[3:]
    except:
        attributes = ""
    try:
        image = driver.find_element('xpath', '//*[@id="mycell"]/div[3]/div/img').get_attribute('src')
    except:
        image = ""

    toWrite = code + '\t' + code_page + '\t' + name + '\t' + attributes + '\t' + image + '\t' + driver.current_url

    with open ('txt.txt','a', encoding='utf-8') as txt:
        txt.write(toWrite + '\n')
        txt.close()
    driver.close()
    driver.switch_to.window(driver.window_handles[0])

def applications_download(code):
    time.sleep(5)
    driver.find_element('xpath', '//html').send_keys(Keys.END)
    time.sleep(2)
    xpath_button = '//a[@id="tab3_app"]'
    button = driver.find_element('xpath', xpath_button)
    webdriver.ActionChains(driver).move_to_element(button).click(button).perform()
    time.sleep(2)
    button1 = driver.find_element('xpath', '//*[@id="example_gsa_app_search_ajax_wrapper"]/div[2]/span')
    buttton2 = driver.find_element('xpath', '//*[@id="example_gsa_app_search_ajax_wrapper"]/div[2]/ul/li[2]/input')
    webdriver.ActionChains(driver).move_to_element(button1).click(button1).perform()
    time.sleep(1)
    webdriver.ActionChains(driver).move_to_element(buttton2).click(buttton2).perform()
    time.sleep(1)
    file = r'C:\Users\example-user\Downloads\ApplicationSearchResult.xls'
    file_move = r'D:\Projetos\Rech\Fleet\Planilhas' + '\\' + code + '.xls'
    while True:
        if os.path.isfile(file):
            shutil.move(file, file_move)
            break
        else:
            time.sleep(5)

def application_table():
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    div = soup.select_one("table#example_equip_details_table_ajax")
    table = pd.read_html(str(div), header=None)[0]
    return table.astype(str)

if __name__ == "__main__":

    driver = webdriver.Chrome()
    #driver.maximize_window()
    start()
