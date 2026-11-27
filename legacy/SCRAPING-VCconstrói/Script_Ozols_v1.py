from selenium import webdriver
import time
import csv
from bs4 import BeautifulSoup

driver = webdriver.Chrome()

with open('links_pagina.csv', 'r', encoding='utf-8') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for linha in reader:
        link = str(linha[0])
        driver.get(link)
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        time.sleep(1)

        xpath = '//*[@id="produto-nome-' + str(linha[1]) + '"]'
        xpath2 = '//*[@id="produto-item-0-0-' + str(linha[1]) + '"]/div[2]/div[1]/div'

        nome = ''
        try:
            nome = driver.find_element('xpath', xpath).text
        except:
            pass

        sku = ''
        try:
            sku = driver.find_element('xpath', xpath2).text
        except:
            pass

        desc = ''
        try:
            desc = driver.find_element('xpath', '//*[@id="descricao-item-0"]/div[2]').text
        except:
            pass

        table = ''
        try:
            table = driver.find_element('xpath', '//*[@id="descricao-item-0"]/div[2]/table').text
        except:
            pass

        garantia = ''
        try:
            garantia = driver.find_element('xpath', '//*[@id="descricao-item-1"]/div[2]/div/div/p').text
        except:
            pass

        instalacao = ''
        try:
            instalacao = driver.find_element('xpath', '//*[@id="descricao-item-3"]/div[2]').text
        except:
            pass

        limp = ''
        try:
            limp = driver.find_element('xpath', '//*[@id="descricao-item-4"]/div[2]/div/div/p').text
        except:
            pass

        image = ''
        imageTemp = ''
        for imagem in soup.find_all('a', attrs={'class' : 'zoom-thumbnail elevatezoom-gallery'}):
            try:
                imageTemp = imagem['data-image']
                if image == '':
                    image = str(imageTemp)
                else:
                    image = image + ' | ' + str(imageTemp)
            except:
                pass
        print(nome)


        with open('REPLACE_IDENTIFIER.txt', 'a', encoding='utf-8') as txt:
            txt.write(nome + '\t' + sku + '\t' + desc.replace('\r', " | ").replace('\n', " | ") + '\t' + table.replace('\r', " | ").replace('\n', " | ") + '\t' + garantia.replace('\r', " | ").replace('\n', " | ") + '\t' + limp.replace('\r', " | ").replace('\n', " | ") + '\t' + instalacao.replace('\r', " | ").replace('\n', " | ") + '\t' + image + '\t' + link + '\n')
            txt.close()
