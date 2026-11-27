import requests
from bs4 import BeautifulSoup
import csv
import time
from selenium import webdriver
import re

driver = webdriver.Chrome()

with open('links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        link = (r[0])
        driver.get(r[0])
        time.sleep(2)
        soup = BeautifulSoup(driver.page_source, "html.parser")

#        result = requests.get(link)
#        time.sleep(1)
#        src = result.content
#        soup = BeautifulSoup(src, 'lxml')
        #print(soup.prettify())
        contem = re.compile('.*colour-grid__item.*')

        for linhas in soup.find_all('span', attrs={'class': 'colour-grid__row colours-per-row-5'}):

            for cores in linhas.find_all('a', attrs={'class': contem}):

                nome = str(cores)

                print(nome)

                with open('cores4.txt', 'a', encoding='utf-8') as txt:
                    txt.write(str(nome))
                    txt.close()
