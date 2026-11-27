import re
import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import csv
import urllib
import sys
import os
import json, datetime


headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
sendCookie = {}

def req(url_req):
    x = 0
    done_req = False
    time.sleep(1.8)
    while done_req == False:
        try:
            # response = requests.get(url_req, headers=headers, cookies=sendCookie, timeout=15)
            response = requests.get(url_req, timeout=60)
        except:
            print("Timeout")
            time.sleep(0.3)
            if x >= 3:
                done_req = True
            x += 1
            continue
        if response.status_code == 200:
            done_req = True
        elif x >= 3:
            done_req = True
        else:
            x += 1
            time.sleep(1)
            print('Erro request - tentativa: ' + str(x) + ' - status code: ' + str(response.status_code))
    return response


def descricao_1(url_req):
    try:
        d = ['Descrição1', 'Descrição2', 'Descrição3', 'Descrição4', 'Descrição5']
        d = '\t'.join(d)
        response = req(url_req)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        for br in soup.find_all("br"):
            br.replace_with("\n")
        descricao = []
        i = 0
        for r in soup.find_all('div', attrs={'class': 'infoProd', 'itemprop': 'description'}):
            try:
                # soup.findChildren
                temp = ''
                for rr in r.findChildren(recursive=False):
                    if temp == '' and rr.get_text() != '' and rr.get_text() not in temp:
                        temp = rr.get_text().strip().replace('\t', ' ').replace('\r\n', '<br>').replace('\n', '<br>')
                    elif rr.get_text() != '' and rr.get_text() not in temp:
                        temp = temp + '<br>' + rr.get_text().strip().replace('\t', ' ').replace('\r\n', '<br>').replace('\n', '<br>')
                descricao.append(temp)
            except:
                pass
            i += 1
        descricao = '\t'.join(descricao)
    except:
        pass
    return descricao, d


# Função 4
def get_dados_prod(url_req, link1):  # Extrair da pagina do produto: nome, descrição, imagens e etc
    try:
        # print("Etapa 4 - pegar dados da página do produto")
        # teste = url_req.split('-')
        id_api = str(url_req.split('-')[len(url_req.split('-')) - 1])
        url_req_1 = 'https://www.voceconstroi.com.br/produto/api/' + id_api
        response = req(url_req_1)
        response.encoding = 'utf-8'
        dict_json = response.json()

        dict_1 = {'Nome': '', 'Fabricante': '', 'CategoriaPrincipalId': '', 'CategoriaPrincipalNome': '', 'ProdutoVariantePrincipalId': '', 'BuyBox': '', 'Informações': '', 'Personalizacoes': ''}

        for r in dict_1.keys():
            try:
                dict_1[r] = dict_json[r]
            except:
                pass

        try:
            dict_1['CategoriaPrincipalNome'] = str(link1.split('/')[len(link1.split('/')) - 1]) + ' > ' + dict_1['CategoriaPrincipalNome']
        except:
            pass

        dict_2 = {'ProdutoVarianteId': '', 'Nome': '', 'SKU': '', 'PrecoDe': '', 'PrecoPor': '', 'Peso': '', 'Comprimento': '', 'Largura': '', 'Altura': '', 'FreteGratis': ''}

        for r in dict_2.keys():
            try:
                dict_2[r] = dict_json['Variantes'][0][r]
            except:
                pass

        atributos = ''
        for r in dict_json['Variantes'][0]['Atributos']:
            try:
                if atributos == '' and str(r['Valor']) != '':
                    atributos = str(r['Nome']) + ': ' + str(r['Valor'])
                elif str(r['Valor']) != '':
                    atributos = atributos + ' | ' + str(r['Nome']) + ': ' + str(r['Valor'])
            except:
                pass

        imagens = ''
        for r in dict_json['Variantes'][0]['Fotos']:
            try:
                if imagens == '':
                    imagens = r['FotoId']
                else:
                    imagens = imagens + ' | ' + r['FotoId']
            except:
                pass

        text_write = ''
        for r in dict_1:
            if text_write == '':
                text_write = str(dict_1[r])
            else:
                text_write = text_write + '\t' + str(dict_1[r])

        for r in dict_2:
            if text_write == '':
                text_write = str(dict_2[r])
            else:
                text_write = text_write + '\t' + str(dict_2[r])

        descricoes, h_descricoes = descricao_1(url_req)

        text_write = text_write + '\t' + atributos + '\t' + imagens + '\t' + url_req + '\t' + link1 + '\t' + descricoes

        head = '\t'.join(list(dict_1.keys())) + '\t' + '\t'.join(list(dict_2.keys())) + '\t' \
               + 'atributos' + '\t' + 'imagens' + '\t' + 'url_req' + '\t' + 'link1' + '\t' + h_descricoes

        path = 'resultado_VoceConstroi_v1.txt'
        if not(os.path.isfile(path)):
            text_write = head + '\n' + text_write
        with open(path, 'a', encoding='utf-8') as txt:
            txt.write(text_write + '\n')
            txt.close()

    except Exception as e:
        print(e)
        print('Erro get_dados_prod ' + url_req)



# função 3
def loop_prod(soup, link1):
    try:
        regex = re.compile('.*produto-spot-item-.*')
        for r in soup.find_all('div', attrs={'id': regex}):
            try:
                link_pro = r.find('a', attrs={'class': 'spot-parte-um'})['href']
                if 'https://www.voceconstroi.com.br' not in link_pro:
                    link_pro = 'https://www.voceconstroi.com.br' + link_pro
                print('Etapa 3 ' + str(datetime.datetime.now()) + ' - Solicitado url: ' + link_pro)
                get_dados_prod(link_pro, link1)
            except:
                print("Erro ao extrair href")
                pass

    except Exception as e:
        print(e)
        print('Erro get_dados_prod')
        pass



# função 2
def loop_de_paginas(link1):
    pg = 1
    ultima_pg = 1
    while pg <= ultima_pg:
        print('Etapa 2 ' + str(datetime.datetime.now()) + ' - Estamos solicitando a página: ' + str(pg) + ' - A última página é: ' + str(ultima_pg))
        link_pg = link1 + '?pagina=' + str(pg)
        response = req(link_pg)
        soup = BeautifulSoup(response.text, 'html.parser')
        for r in soup.find_all('div', attrs={'class': 'bgResultadosCat fbits-info-bottom'}):
            for rr in r.find_all('ul'):
                for rrr in rr.find_all('a'):
                    try:
                        if int(rrr.get_text()) > ultima_pg:
                            ultima_pg = int(rrr.get_text())
                    except:
                        pass
        loop_prod(soup, link1)
        pg = pg + 1



# função 1
if __name__ == '__main__':
    pasta = os.getcwd() + '\\'
    lista_link = pasta + str(r'lista_links.csv')
    try:
        with open(lista_link, 'r', encoding='utf-8', errors='ignore') as lb:
            reader = csv.reader(lb, delimiter=",")
            data = list(reader)
            row_count = len(data)
            i = 0
            for r in data:
                qtd = len(r)
                if i >= 0:
                    link1 = r[0] # Link da categoria
                    print('Etapa 1 ' + str(datetime.datetime.now()) + ' - solicitado - i: ' + str(i) + ' - Total: ' + str(row_count) + ' - Cod: ' + str(link1))
                    loop_de_paginas(link1)
                i += 1
    except:
        print("Fudeu")
