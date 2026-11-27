from bs4 import BeautifulSoup
import requests
import time
import datetime


for list in range(1, 319):

    link = ('https://www.distacdistribuidora.com.br/components/products-grid.php?page=' + str(list))
    resposta = requests.get(link)
    time.sleep(0.4)
    src3 = resposta.content
    soup = BeautifulSoup(src3, 'lxml')

    for r in soup.find_all('div', attrs={'class': 'product-card__name'}):

        link2 = (r.find('a')['href'])
        resposta = requests.get(link2)
        time.sleep(0.4)
        src2 = resposta.content
        soup2 = BeautifulSoup(src2, 'html.parser')
        try:
            name = soup2.find('h1').get_text()
        except:
            pass
        try:
            feat = soup2.find('ul', attrs={'class': 'product__features mt-2'}).get_text().replace('\n', " | ")
        except:
            pass
        try:
            desc = soup2.find('div', attrs={'class': 'typography'}).get_text().replace('\n', "<br>")
        except:
            pass

        img = ''
        try:
            for r2 in soup2.find_all('div', attrs={'class': 'product-gallery__featured'}):
                image = r2.find('img')
                image = image['src']
        except:
            pass

        print(link2 + str(datetime.datetime.now()))

        with open('distac_v4.txt', 'a', encoding='utf-8') as txt:

            txt.write(str(name) + '\t' + str(desc) + '\t' + str(feat) + '\t' + str(link2) + str(image) + '\n')
            txt.close()
