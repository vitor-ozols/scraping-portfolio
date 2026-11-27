from selenium import webdriver
from bs4 import BeautifulSoup
import time
import json
import re
import requests
import datetime

driver = webdriver.Chrome()

def seq(link):

    driver.get(link)
    time.sleep(1)
    soup = BeautifulSoup(driver.page_source, "html.parser")

    for produto in soup.find_all('article', attrs={'class' : 'list-products'}):

        produto2 = produto.find('a')['href']
        driver.get(produto2)
        time.sleep(2)
        soup2 = BeautifulSoup(driver.page_source, "html.parser")
        resposta = requests.get(produto2)
        soup3 = BeautifulSoup(resposta.content, 'html.parser')
        data = ''
        for r in soup3.find_all('script'):
            try:
                if 'productEans' in str(r.get_text):
                    data = str(r).replace('<script>\nvtex.events.addData(', '')
                    data = data.replace(');\n</script>', '')
                    data = json.loads(data)
            except:
                data = ""
                pass

        name = soup2.find('title').get_text()
        desc = soup2.find('div', attrs={'class': 'productDescription'}).get_text().replace("\n", "<br>").replace('\r', '<br>')
        imageTemp = ''
        image = ''
        for imagem in soup2.find_all('a', attrs={'id': 'botaoZoom'}):
            try:
                imageTemp = imagem['zoom']
                if image == '':
                    image = str(imageTemp)
                else:
                    image = image + ' | ' + str(imageTemp)
            except:
                pass


        cat = ''
        try:
            cat = soup2.find('td', attrs={'class': 'value-field PDF'}).get_text()
        except:
            pass

        print(datetime.datetime.now())

        with open('scraping_belgo_vFINAL.txt', 'a', encoding='utf-8') as txt:
            txt.write(name + '\t' + desc + '\t' + image + '\t' + cat + '\t' + produto2 + '\t' + str(data) + '\n')
            txt.close()


for r in range(1, 4):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f1%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)

for r in range(1, 4):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f1%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)

for r in range(1, 5):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f7%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)

for r in range(1, 3):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f10%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)

for r in range(1, 3):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f11%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)

for r in range(1, 1):

    link = 'https://loja.arcelormittal.com.br/buscapagina?fq=C%3a%2f13%2f14%2f&PS=15&sl=55d2c8c1-b674-4270-9545-b486c347a240&cc=15&sm=0&PageNumber=' + str(r)
    seq(link)
