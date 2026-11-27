import requests
from bs4 import BeautifulSoup
import time
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import json
import datetime

driver = webdriver.Chrome()

def ozols(link):
    try:
        driver.get(link)
    except:
        pass
    time.sleep(5)
    soup = BeautifulSoup(driver.page_source, "html.parser")
    print(link + " " + str(datetime.datetime.now()))

    for sku in soup.find_all('li', attrs={'class': 'bf-shelf-item'}):

        link = ('https://www.tramontinastore.com/api/catalog_system/pub/products/search/?fq=productId:' + str(sku.get('data-id')))
        linkproduto = (sku.find('link')['href'])


        try:
            driver.get(linkproduto)
        except:
            pass

        time.sleep(0.4)

        soup2 = BeautifulSoup(driver.page_source, "html.parser")

        dimensoes = ''

        for gg in soup2.find_all('section', attrs={'data-anchor': "specification"}):
            for gg2 in gg.find_all('div', attrs={'class': 'bf-product-table__row'}):
                try:
                    dimensoes = dimensoes + ' | ' + gg2.find('span').get_text() + ": " + gg2.find('strong').get_text()
                except:
                    pass



        try:
            resposta = requests.get(link)
        except:
            pass

        try:
            dados = resposta.json()
        except:
            pass

        for item in dados:
            try:
                nome_produto = item['productName'].replace('\n', "<br>")
            except:
                nome_produto = ''
                pass

            try:
                sku = item['productId'].replace('\n', "<br>")
            except:
                sku = ''
                pass

            try:
                ean = item['items'][0]['ean'].replace('\n', "<br>")
            except:
                ean = ''
                pass

            try:
                Vid = item['items'][0]['Videos'].replace('\n', "<br>")
            except:
                Vid = ''
                pass

            try:
                Feat1 = item['metaTagDescription'].replace('\n', "<br>")
            except:
                Feat1 = ''
                pass

            try:
                Feat2 = item['items'][0]['complementName'].replace('\n', "<br>")
            except:
                Feat2 = ''
                pass

            try:
                Feat3 = item['Informações Gerais'].replace('\n', "<br>")
            except:
                Feat3 = ''
                pass

            try:
                Rec1 = item['Recomendações de Uso'].replace('\n', "<br>")
            except:
                Rec1 = ''
                pass

            try:
                Unit = item['items'][0]['measurementUnit'].replace('\n', "<br>")
            except:
                Unit = ''
                pass

            try:
                Multp = item['items'][0]['unitMultiplier'].replace('\n', "<br>")
            except:
                Multp = ''
                pass


            carac = ''
            try:
                for l1 in item['Características']:
                    if str(l1) != 'Itens':
                        carac = carac + " | " + str(l1) + ': ' + str('#'.join(item[l1]))
                carac = carac[3:].replace('\n', "<br>")
            except:
                pass
            det2 = ''

            try:
                for det in item['Detalhes']:
                    det2 = det2 + " | " + str(det) + ": " + str("#".join(item[det]))
                det2 = det2[3:].replace('\n', "<br>")
            except:
                pass

            part2 = ''
            try:
                for part in item['Particularidades']:
                    part2 = part2 + " | " + str(part) + ": " + str("#".join(item[part]))

                part2 = part2[3:].replace('\n', "<br>")
            except:
                pass

            imagens = ''
            try:
                for imagem in item['items'][0]['images']:
                    if imagens == '':
                        imagens = imagem['imageUrl']
                    else:
                        imagens = imagens + ' | ' + imagem['imageUrl']
            except:
                pass

            with open('Tramontina_00000000.txt', 'a', encoding='utf-8') as txt:
                txt.write(str(nome_produto) + '\t' + str(sku) + '\t' + str(ean) + '\t' + str(imagens) + '\t' + str(
                    link) + '\t' + str(Vid) + '\t' + str(Feat1) + '\t' + str(Feat2) + '\t' + str(Feat3) + '\t' + str(
                    Rec1) + '\t' + str(Unit) + '\t' + str(Multp) + '\t' + str(carac) + '\t' + str(det2) + '\t' + str(
                    part2) + '\t' + str(dimensoes) + '\t' + str(linkproduto) + '\n')




for list in range(1, 753):

    link = ('https://www.tramontinastore.com/***?page=' + str(list))

    ozols(link)
