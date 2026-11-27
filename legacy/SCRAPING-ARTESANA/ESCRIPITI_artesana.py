import requests
from bs4 import BeautifulSoup
import csv
import re
import time


with open('lista_codigos.csv', 'r', encoding='utf-8') as t:
    reader = csv.reader(t)
    for linha in reader:
        link = 'https://www.artesana.com.br/busca?busca=' + str(linha[0])
        time.sleep(1)

        resposta = requests.get(link)

        soup = BeautifulSoup(resposta.content, 'html.parser')

        for produto in soup.find_all('a', attrs={'class': 'spot-parte-dois'}):

            linkproduto = 'https://www.artesana.com.br/' + produto['href']

            resposta2 = requests.get(linkproduto)
            time.sleep(1)
            soup2 = BeautifulSoup(resposta2.content, 'html.parser')
            nome = soup2.find('title').get_text().replace('\r', " ").replace('\n', " ")
            price = soup2.find('div', attrs={'class': 'precoPor'}).get_text()

            contador = 0

            Coluna1 = ""
            Coluna2 = ""
            Coluna3 = ""
            Coluna4 = ""
            Coluna5 = ""


            for descricoes in soup2.find_all('div', attrs={'class' : 'infoProd', 'itemprop': 'description'}):
                contador = contador + 1

                if contador == 1:
                    Coluna1 = re.sub(' +', ' ', descricoes.get_text().replace('\r', "<br>").replace('\n', "<br>"))
                if contador == 2:
                    Coluna2 = re.sub(' +', ' ', descricoes.get_text().replace('\r', "<br>").replace('\n', "<br>"))
                if contador == 3:
                    Coluna3 = re.sub(' +', ' ', descricoes.get_text().replace('\r', "<br>").replace('\n', "<br>"))
                if contador == 4:
                    Coluna4 = re.sub(' +', ' ', descricoes.get_text().replace('\r', "<br>").replace('\n', "<br>"))
                if contador == 5:
                    Coluna5 = re.sub(' +', ' ', descricoes.get_text().replace('\r', "<br>").replace('\n', "<br>"))

          #  print(Coluna1 + '\t' + Coluna2 + '\t' + Coluna3 + "\t" + Coluna4 + '\n')

            imageTemp = ''
            image = ''

            for imagem in soup2.find_all('img', attrs={'width': '1000'}):
                try:
                    imageTemp = imagem['src']
                    if image == '':
                        image = str(imageTemp)
                    else:
                        image = image + ' | ' + str(imageTemp)
                except:
                    pass

        with open('scraping_artesana_v5.txt', 'a', encoding='utf-8') as txt:
            txt.write(link + '\t' + linkproduto + '\t' + nome + '\t' + price + '\t' + Coluna1 + '\t' + Coluna2 + '\t' + Coluna3 + '\t' + Coluna4 + '\t' + Coluna5 + '\t' + image + '\n')
            txt.close()
        print(linkproduto + " Pagina copiada!")
