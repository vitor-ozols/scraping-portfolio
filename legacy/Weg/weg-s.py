from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def wait(xpath):
    while True:
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpath)))
            break
        except:
            time.sleep(3)

def checker():
    time.sleep(5)
    xpath_sucess = '//h1[@class="product-card-title page-header xtt-nbb"]'
    xpath_fail = '//*[@class="xtt-results-title"]//*[contains(., "Resultado não encontrado!")]'
    xpath_no_code = '//td[@class="wrap"]'
    while True:
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_sucess)))
            check = True
            break
        except:
            pass
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_fail)))
            check = False
            break
        except:
            pass
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_no_code)))
            check = False
            break
        except:
            pass
        try:
            n = driver.find_element(By.XPATH, '//a[@class="btn btn-link btn-flex search-product  disabled"]').text
            if n == 'PRODUTOS\n(0)':
                check = False
                break
        except:
            pass
    return check

def colect(s_code):
    wait('//h1[@class="product-card-title page-header xtt-nbb"]')
    try:
        code = driver.find_element(By.XPATH, '//small[@class="product-card-info"]').text
    except:
        code = ""
    try:
        name = driver.find_element(By.XPATH, '//h1[@class="product-card-title page-header xtt-nbb"]').text
    except:
        name = ""
    try:
        resumo = str(driver.find_element(By.XPATH, '//div[@class="xtt-product-description"]').text).replace('\n',"<br>")
    except:
        resumo = ""
    try:
        principais = str(driver.find_element(By.XPATH, '//section[@class="yCmsContentSlot product-row-about"]').text).replace('\n',"<br>")
    except:
        principais = ""
    try:
        att = ""
        att_names = driver.find_elements(By.XPATH, '//section[@class="product-row-techspecs "]//th')
        att_values = driver.find_elements(By.XPATH, '//section[@class="product-row-techspecs "]//td')
        for name_att, value_att in zip(att_names, att_values):
            att = att + " | " + name_att.text + ": " + value_att.text
        attributes = att[3:]
    except:
        attributes = ""
    try:
        att = ""
        resumo_att_names = driver.find_elements(By.XPATH, '//div[@class="row product-info-specs"]//th')
        resumo_att_values = driver.find_elements(By.XPATH, '//div[@class="row product-info-specs"]//td')
        for r_name, r_value in zip(resumo_att_names, resumo_att_values):
            att = att + " | " + r_name.text + ": " + r_value.text
        r_attributes = att[3:]
    except:
        r_attributes = ""
    try:
        image = driver.find_element(By.XPATH, '//a[@class="xtt-product-image-zoom"]').get_attribute('href')
    except:
        image = ""
        pass
    to_write = s_code + '\t' + code + '\t' + name + '\t' + resumo + '\t' + principais + '\t' + attributes + '\t' + r_attributes + '\t' + image + '\t' + driver.current_url
    print(to_write)
    with open('weg.txt','a',encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()

def start():
    codes = open('codes.txt', encoding='utf-8').read().split('\n')
    c = 0
    for code in codes:
        c = c + 1
        if c >= 272:
            print(str(c))
            input_element = driver.find_element(By.XPATH, '//input[@class="form-control input-sm"]')
            input_element.send_keys(code)
            time.sleep(1)
            input_element.send_keys(Keys.ENTER)
            check = checker()
            if check == True:
                colect(code)

if __name__ == "__main__":
    driver = webdriver.Chrome()
    driver.get('https://www.weg.net/institutional/BR/pt/')
    time.sleep(2)
    wait('//input[@class="form-control input-sm"]')
    start()
