import requests
from bs4 import BeautifulSoup
import csv

csvfile = open('diferpan_v666.csv', 'a',  encoding='utf-8')

csvwriter = csv.writer(csvfile)

for sku in range(19726, 30000):

    link = ('https://cdn.diferpan.com.br/v1/produtos/' + str(sku))
    result = requests.get(link)
    src = result.content
    soup = BeautifulSoup(src, 'lxml')
    Tudo = soup.find_all("body")
    print(Tudo)
    with open('ibaaaaaagens.txt', 'a', encoding='utf-8') as txt:
        txt.write(str(Tudo) + '\n')
