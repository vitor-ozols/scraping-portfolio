import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import numpy as np
from random import choice

def telhanorte(driver, ean, file):
    obs = 'Dimensionais Junto com Especificações | Site sem Part Code'
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//span[@rv-text="state.productReference"]')))
    sku = driver.find_element(By.XPATH, '//span[@rv-text="state.productReference"]').text
    api_catalogue = 'https://www.telhanorte.com.br/api/catalog_system/pub/products/search/?fq=productId%3A' + sku
    json_data = requests.get(api_catalogue).json()
    try:
        brand = json_data[0]['brand']
    except:
        brand = ""
    try:
        part_code = json_data[0]['Código do Fornecedor'][0]
    except:
        part_code = ""
    try:
        name = json_data[0]['productName']
    except:
        name = ""
    try:
        desc = json_data[0]['Benefícios'][0]
    except:
        desc = ""
    try:
        category = json_data[0]['categories'][0]
    except:
        category = ""
    try:
        ean_site = json_data[0]['items'][0]['ean']
    except:
        ean_site = ""
    try:
        images = ""
        for i in json_data[0]['items'][0]['images']:
            images = images + " | " + i['imageUrl']
        images = images[3:]
    except:
        images = ""
    try:
        attributes = ""
        for att_name in json_data[0]['allSpecifications']:
            attributes = attributes + " | " + att_name + ": " + str(json_data[0][att_name][0])
        attributes = attributes[3:]
    except:
        attributes = ""
    to_write = str(brand + '\t' + part_code + '\t' + name + '\t' + desc + '\t' + attributes + '\t' + category + '\t' + images + '\t' + ean_site + '\t' + ean + '\t' + driver.current_url + "\t" + "Telha Norte" + '\t' + obs).replace('\n', "<br>")
    with open(file, 'a', encoding='utf-8') as txt:
        txt.write(to_write + '\n')
        txt.close()
    n = str(open('contador.txt', 'r', encoding="utf8").read())
    print('Registrado o Produto ' + n + ' com EAN: ' + ean + " | Loja Telhanorte")
