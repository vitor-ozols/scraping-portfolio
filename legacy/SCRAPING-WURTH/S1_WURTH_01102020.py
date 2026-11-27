from os import environ as _legacy_environ
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time, csv
from bs4 import BeautifulSoup
from datetime import datetime

driver = webdriver.Chrome()

driver.get('https://eshop.wurth.com.br/wurth/b2b/login')
driver.maximize_window()
driver.find_element('xpath', '//*[@id="ipt-login-email"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
time.sleep(0.2)
driver.find_element('xpath', '//*[@id="ipt-login-password"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_2'])
time.sleep(0.2)
cnpj = driver.find_element('xpath', '//*[@id="input-cpfcnpj"]')
cnpj.send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_3'])
time.sleep(0.2)
cnpj.send_keys(Keys.TAB)
cnpj.send_keys(Keys.TAB)
time.sleep(5)
try:
    cnpj.send_keys(Keys.ENTER)
except:
    pass
time.sleep(10)

name = ''
desc = ''
catalogo = ''
desenho = ''
desenho2 = ''
inf_geral = ''
mod_usar = ''
cat = ''
cuid = ''
cross = ''
video = ''
cat_temp = ""

for r in range(134, 9999):

    link1 = 'https://eshop.wurth.com.br/wurth/b2r/vitrine?No=' + str(r) + '&Nr=AND%28product.siteId%3Awurthb2b2c%2COR%28product.catalogId%3Acatalog100001%29%29&Nrpp=1&Ntt=Qu%C3%ADmicos&categId=cat540029&subCategId=cat540030'
    driver.get(link1)

    time.sleep(1)
    soup = BeautifulSoup(driver.page_source, "html.parser")
    try:
        att = soup.find('div', attrs={'class' : 'lst-categorias subcategorias'})
        linko = att.find('a')['href']
    except:
        break
    driver.get(linko)
    time.sleep(2)
    soup2 = BeautifulSoup(driver.page_source, "html.parser")

    try:
        name = soup.find('div', attrs={'class': 'desc-categoria'}).get_text().replace('\t', "").replace('\n', "").strip("  ")
    except:
        name = ""
        pass
    try:
        desc = str(soup2.find('div', attrs={'class':'infos-produto'}).get_text()).replace('\n', '<br>').replace(('\t', " "))
    except:
        desc = ""
        pass
    try:
        tabela = (str(driver.find_element('xpath', '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody').text).replace('\n', " | ")).replace('| 0', "\n0")
    except:
        tabela = ""
        pass

    catalogo = ""
    cat_temp = ""
    try:
        catalogo = ""
        cat_temp = ""
        for r1 in soup2.find_all('div', attrs={"class":'download-manual pull-left'}):
            cat_temp = r1.find('a')['href']
            catalogo = cat_temp + " | " + catalogo
    except:
        catalogo = ""
        pass
    try:
        desenho = driver.find_element('xpath', '//*[@id="desenhoTecnico"]/p/img').get_attribute('src')
    except:
        desenho = ""
        pass
    try:
        desenho2 = driver.find_element('xpath', '//*[@id="desenhoTecnico"]/p[2]/img').get_attribute('src')
    except:
        desenho2 = ""
        pass
    try:
        inf_geral = str(driver.find_element('xpath', '//*[@id="infoGeral"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        inf_geral = ""
        pass
    try:
        mod_usar = str(driver.find_element('xpath', '//*[@id="modoUsar"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        mod_usar = ""
        pass
    try:
        cat = str(soup2.find("div", attrs={'class': 'area-breadcrumb'}).find('ul').get_text).replace("\n", " | ").replace(('\t', " "))
    except:
        cat = ""
        pass
    try:
        cuid = str(driver.find_element('xpath', '//*[@id="cuidadosEspeciais"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        cuid = ""
        pass
    try:
        cross = str(driver.find_element('xpath', '//*[@id="carousel-voce-pode-precisar"]/div/div').text).replace('\n', " | ").replace(('\t', " "))
    except:
        cross = ""
        pass
    try:
        video = driver.find_element('xpath', '//*[@id="exibeVideo"]').get_attribute('src')
    except:
        video = ""
        pass

    tudo = name + '\t' + desc + '\t' + '\t' + catalogo + '\t' + desenho + '\t' + desenho2 + '\t' + inf_geral + '\t' + mod_usar + '\t' + cat.replace('\t',"") + '\t' + cuid + '\t' + cross + '\t' + video + '\t' + linko

#    Escrever = str(driver.find_element_by_xpath('//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody').text) + "\t" + tudo + "\n"

    try:
        CODS = int(str(driver.find_element('xpath', '//*[@id="conteudo-dados-produtos"]/div[3]').text)[0:3])
    except:
        CODS = int(str(driver.find_element('xpath', '//*[@id="conteudo-dados-produtos"]/div[3]').text)[0:2])
        pass
    ESCREVER2 = "X"

    SKU = ""
    NOME = ""
    UNMIN = ""

    for Table in range(1, (int(CODS)+1)):
        try:
            XPATH1 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[' + str(Table) + ']/td[1]/a'
        except:
            XPATH1 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[1]/td[1]/a'
            continue

        try:
            XPATH2 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[' + str(Table) + ']/td[2]'
        except:
            XPATH2 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[1]/td[2]'
            continue

        try:
            XPATH3 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[' + str(Table) + ']/td[4]'
        except:
            XPATH3 = '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody/tr[1]/td[4]'
            continue

        try:
            SKU = driver.find_element('xpath', XPATH1).text
        except:
            SKU = ""
            pass
        try:
            NOME = driver.find_element('xpath', XPATH2).text
        except:
            NOME = ""
            pass
        try:
            UNMIN = str((driver.find_element('xpath', XPATH3).text).replace("\n", ",").replace(" ", "")).replace('\t', "")
        except:
            UNMIN = ""
            pass


        ESCREVER2 = SKU + '\t' + NOME + '\t' + UNMIN + '\t' + tudo


        with open('quimicos.txt', 'a', encoding='utf-8') as txt:
            txt.write(ESCREVER2 + '\n')
            txt.close()

    print("Página: " + str(r) + " | " + str(datetime.now()) + " | " + catalogo)

driver.close()
