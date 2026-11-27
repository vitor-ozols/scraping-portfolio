from os import environ as _legacy_environ
from selenium import webdriver
import time, csv
from bs4 import BeautifulSoup
import pandas as pd


options = webdriver.ChromeOptions()
options.add_argument("user-data-dir=C:\\Users\\example-user\\AppData\\Local\\Google\\Chrome\\User Data\\Profile2") #Path to your chrome profile
driver = webdriver.Chrome(options=options)
# login
driver.get('https://eshop.wurth.com.br/wurth/b2b/login')
driver.maximize_window()
driver.find_element('xpath', '//*[@id="ipt-login-email"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
time.sleep(0.2)
driver.find_element('xpath', '//*[@id="ipt-login-password"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_2'])
time.sleep(0.2)
driver.find_element('xpath', '//*[@id="input-cpfcnpj"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_3'])
time.sleep(0.2)
driver.find_element('xpath', '//*[@id="bt-logar"]').click()

time.sleep(5)

name = ''
desc = ''
image = ''
catalogo = ''
desenho = ''
desenho2 = ''
inf_geral = ''
mod_usar = ''
cat = ''
cuid = ''
cross = ''
video = ''

for r in range(0, 1228):

    link1 = 'https://eshop.wurth.com.br/wurth/b2r/vitrine?No=' + str(r) + '&Nr=AND%28product.siteId%3Awurthb2b2c%2COR%28product.catalogId%3Acatalog100001%29%29&Nrpp=1&Ntt=*'
    driver.get(link1)
    time.sleep(1)
    soup = BeautifulSoup(driver.page_source, "html.parser")

    att = soup.find('div', attrs={'class' : 'lst-categorias subcategorias'})
    linko = att.find('a')['href']

    driver.get(linko)
    time.sleep(2)
    soup2 = BeautifulSoup(driver.page_source, "html.parser")

    tabela = pd.read_html(driver.page_source)
    pd.read_excel

    tabela[1].to_excel('teste.xlsx')
