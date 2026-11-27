from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time, csv
from bs4 import BeautifulSoup

def replaces(mystring):
    mystring = mystring.replace('\n', " ").replace('\t', " ").strip(" ")
    mystring = ' '.join(mystring.split())
    return mystring

def replaces2(mystring):
    mystring = mystring.replace('\n', ";<br>- ").replace('\t', " ").strip(" ")
    mystring = ' '.join(mystring.split())
    return mystring

driver = webdriver.Chrome()
driver.get('https://dexpecas.com/produtos/?orderby=date&jws_theme_sortby=-1')
time.sleep(5)

soup = BeautifulSoup(driver.page_source, "html.parser")
for r in soup.find_all('div', attrs={'class':'tb-footer-content'}):
    url = r.find('a')['href']
    driver.get(url)
    time.sleep(2)
    soup2 = BeautifulSoup(driver.page_source, "html.parser")

    cod = ''

    for r2 in soup2.find_all('div', attrs={'class':'tb-product-sku single-product-sku'}):
        cod = r2.get_text()

    name = ''

    for r2 in soup2.find_all('div', attrs={'itemprop':'name'}):
        name = r2.get_text()

    desc = ''

    desc = soup2.find('div', attrs={'class':'panel entry-content wc-tab'}).get_text()

    dimen = ''

    for r2 in soup2.find_all('td', attrs={'class':'product_dimensions'}):
        dimen = r2.get_text()

    peso = ''

    for r2 in soup2.find_all('td', attrs={'class':'product_weight'}):
        peso = r2.get_text()

    appl = ''

    for r2 in soup2.find_all('div', attrs={'class':'woocommerce-product-details__short-description'}):
        appl = r2.get_text()

    origem1 = ''

    for r2 in soup2.find_all('span', attrs={'class':'label label-genuino'}):
        origem1 = r2.get_text()

    origem2 = ''

    for r2 in soup2.find_all('span', attrs={'class':'label label-renovada'}):
        origem2 = r2.get_text()

    image = ''

    for r2 in soup2.find_all('div', attrs={'class':'yith_magnifier_zoom_wrap'}):
        image = r2.find('a')
        image = image['href']

    img2 = ''

    for r2 in soup2.find_all('div', attrs={'class':'cycle-carousel-wrap'}):

        for r3 in r2.find_all('img'):
            temp = r3['src']
            if img2 == '':
                img2 = temp
            else:
                img2 = img2 + ' | ' + temp

    cod = replaces(mystring=cod)
    name = replaces(mystring=name)
    desc = replaces2(mystring=desc)
    dimen = replaces(mystring=dimen)
    peso = replaces(peso)
    origem1 = replaces(origem1)
    origem2 = replaces(origem2)
    appl = replaces(appl)


    with open('scrapping_dexpecas_v2.txt','a', encoding='utf-8') as txt:

        txt.write(cod + '\t' + name + '\t' + desc + '\t' + dimen + '\t' + peso + '\t' + origem1 + '\t' + origem2 + '\t' + appl + '\t' + image + '\t' + img2 + '\n' )
        txt.close()

driver.close()
