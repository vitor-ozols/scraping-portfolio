import requests
from bs4 import BeautifulSoup

url = 'https://fueltech.com.br/pages/oficinas-parceiras'
resposta = requests.get(url).content

soup = BeautifulSoup(resposta, 'lxml')

tag = soup.find_all('div', attrs={'class':'shg-rich-text shg-theme-text-content'})

for r in tag:
    try:
        data = r
        data = str(data).replace('\n', " | ")
        print(data)
    except:
        pass
