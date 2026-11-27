import requests
from bs4 import BeautifulSoup
import datetime, time

for list in range(582, 637):
    try:
        link = ('https://www.condorbrasil.com.br/farol/condor/catalogo/completo?c=&pagina=' + str(list))
        resposta = requests.get(link)
        time.sleep(0.4)
        src = resposta.content
        soup = BeautifulSoup(src, 'lxml')
        print("pagina " + str(list) + " de 637 " + str(datetime.datetime.now()))
    except:
        print("pagina " + str(list) + " deu erro")
        pass

    for r in soup.find_all('div', attrs={'class': 'footer-catalogo'}):
        link2 = r.find('a')['href']
        link3 = 'https://www.condorbrasil.com.br' + str(link2)
        resposta = requests.get(link3)
        time.sleep(1)
        src2 = resposta.content
        soup2 = BeautifulSoup(src2, 'lxml')

        espec = ''

        for data in soup2.find_all('div', attrs={'class': 'col-md-6'}):

            for data3 in data.find_all('ul'):

                for data2 in data3.find_all('li'):
                    temp = data2.get_text().replace("\r", " ").replace("\n", " ").strip(' ')
                    temp2 = data2.find('strong').get_text().replace("\r", " ").replace("\n", " ").strip(' ')

                    if temp2 != "Dimensões do produto":
                        if espec == '':
                            espec = str(temp)
                        else:
                            espec = espec + " | " + str(temp)
        try:
            desc2 = soup2.find('div', attrs={'class': 'page-heading double-space-top'}).get_text().replace("\r", " ").replace("\n", " ").strip(' ')
        except:
            pass
            image2 = ''
        for image in soup2.find_all('meta', attrs={'property': 'og:image'}):
            try:
                image2 = image['content']
            except:
                pass

        name = soup2.find('h1', attrs={'class': 'title'}).get_text().replace("\r", " ").replace("\n", " ").strip(' ')

        with open('scraping_condor_v2.txt', 'a', encoding='utf-8') as txt:
            txt.write(link2 + '\t' + name + '\t' + espec + '\t' + desc2 + '\t' + image2 + '\n')
            txt.close()
