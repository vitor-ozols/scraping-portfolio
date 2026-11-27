import requests, time, csv, pytesseract
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import pandas as pd
from numpy.core.defchararray import add
from PIL import Image
from tabulate import tabulate
from datetime import datetime

pytesseract.pytesseract.tesseract_cmd = r'C:\Users\example-user\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

link1 = 'https://www.blukit.com.br/buscar?procurar=*'
driver = webdriver.Chrome()
driver.get(link1)

#variáveis vazias
name=""
desc=""
pdf=""
text=""
img_app=""
tabela = ""
tabela2 = ""
video = ""
box = ""
carac = ""
TABELA1 = ""
img1 = ""
ref = 'null'
link2 = ""

for pag in range(1334, 1442):
    xpath_pag = '/html/body/div[2]/div/div[2]/div[2]/ul/li[' + str(pag) + ']/a'
    try:
        LLLL = driver.find_element('xpath', xpath_pag)
        webdriver.ActionChains(driver).move_to_element(LLLL).perform()
        link2 = LLLL.get_attribute('href')
    except:
        while len(link2) == 0:
            try:
                driver.find_element('xpath', '/html/body').send_keys(Keys.END)
                time.sleep(5)
                LLLL = driver.find_element('xpath', xpath_pag)
                webdriver.ActionChains(driver).move_to_element(LLLL).perform()
                link2 = LLLL.get_attribute('href')
            except:
                link2 = ""

    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    driver.get(link2)
    time.sleep(2)

    #tabela com código e dados - concatena o header com o valor da célula
    try:
        tabela = pd.read_html(driver.page_source, header=None, index_col=None)[0]
        tabela = tabela.astype(str)
    except:
        tabela = ""

    try:
        tabela2 = pd.read_html(driver.page_source, header=None, index_col=None)[1]
        tabela2 = tabela2.astype(str)
    except:
        tabela2 = ""
        pass

    if str(tabela2).find("Referência") >= 0:
        tabela = pd.concat([tabela, tabela2], join='inner')
        tabela = tabela.astype(str)

    try:
        pecas = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[4]/p/strong').text
    except:
        pecas = -1

    if str(pecas).find('Peças de Reposição') > -1:
        tabela = pd.read_html(driver.page_source, header=None, index_col=None)[0]
        tabela = tabela.astype(str)

    try:
        tabela.columns = tabela.iloc[0]
    except:
        pass
    try:
        a = tabela.to_numpy().astype(str)
        b = tabela.columns.to_numpy().astype(str)
        dt = pd.DataFrame(add(add(b, ': '), a), tabela.index, tabela.columns)

        if str(dt).find('Referência: Referência') > -1:
            dt = dt.drop(0)

        TABELA1 = pd.Series(dt.values.tolist()).str.join(' | ')
    except:
        pass

    try:
        ref = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[1]/span/span').text
    except:
        ref = "null"
        pass

    #Variáveis para tabela 2
    try:
        name = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[1]/h1').text
    except:
        name = ""
        pass
    try:
        desc = str(driver.find_element('xpath', '/html/body/div[2]/div/div[2]/p').text).replace('\r', " ").replace("\n", " ")
    except:
        desc = ""
        pass
    try:
        pdf = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[3]/a').get_attribute('href')
    except:
        pdf = ""
        pass
    try:
        img_app = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[5]/p/img').get_attribute('src')
    except:
        img_app = ""
        pass

    try:
        video = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div[5]/p/iframe').get_attribute('src')
    except:
        video = ""
        pass

    soup = BeautifulSoup(driver.page_source, 'lxml')
    try:
        box = soup.find_all('div', attrs={'class': 'box'})
    except:
        pass

    text = ""

    try:

        for R in box:
            carac = R.find_all('p', attrs={'style': 'margin-left:40px'})

            text_temp = ""

            for RR in carac:
                URLS = RR.find_all('img', alt=True)

                text_temp =""

                for RRR in URLS:

                    url_img = 'https://www.blukit.com.br' + str(RRR['src'])

                    im = Image.open(requests.get(url_img, stream=True).raw)
                    text_temp = str(pytesseract.image_to_string(im, lang='eng')).replace('\n\n', " - ").replace("\n", " ")

                    text = text_temp + ";<br>- " + text
    except:
        text=""
        pass

    img1 = ""
    img1_temp = ""

    for IMAGES in soup.find_all('a', attrs={'itemprop':'image'}):

        img1_temp = IMAGES['href']
        img1 = img1_temp + " | " + img1

    TABELA2 = {'ref':[ref],'name':[name],'desc':[desc],'text':[text],"img1":[img1],'img_app':[img_app],'pdf':[pdf],'video':[video],'link':[link2]}

    TAB = pd.DataFrame(TABELA2)
    TAB1 = pd.DataFrame(TABELA1)

    JUNCAO = (TAB.join(TAB1, how='right'))

    JUNCAO['ref'].fillna(method='ffill', inplace=True)
    JUNCAO['name'].fillna(method='ffill', inplace=True)
    JUNCAO['desc'].fillna(method='ffill', inplace=True)
    JUNCAO['text'].fillna(method='ffill', inplace=True)
    JUNCAO['img1'].fillna(method='ffill', inplace=True)
    JUNCAO['img_app'].fillna(method='ffill', inplace=True)
    JUNCAO['pdf'].fillna(method='ffill', inplace=True)
    JUNCAO['video'].fillna(method='ffill', inplace=True)
    JUNCAO['link'].fillna(method='ffill', inplace=True)

    print('PÁGINA: ' + str(pag))

    JUNCAO.to_csv('BLUKIT_00000000_v4.csv', sep='\t', float_format='str', encoding='utf-8', header=False,
                  index=False, mode='a')
    print(tabulate(JUNCAO, headers="keys"))

    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    time.sleep(2)
