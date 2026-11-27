from selenium import webdriver
import time, csv
from bs4 import BeautifulSoup
import wget

with open('docol.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    driver = webdriver.Chrome()

    for r in reader:
        URL = r[0]
        driver.get(URL)
        time.sleep(2)
        soup = BeautifulSoup(driver.page_source, "html.parser")

        for a in soup.find_all('div', attrs={'class':'col col-left produto-imagens'}):
            url = a.find('a')['href']
            imagem = 'https://www.docol.com.br' + url
            print(imagem)
            wget.download(imagem, r[1])
