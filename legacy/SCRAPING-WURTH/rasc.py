from os import environ as _legacy_environ
from selenium import webdriver
import time, csv
from bs4 import BeautifulSoup
from retrying import retry

@retry()
def Tentando_Conectar():
    Print("Tentando conectar")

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

time.sleep(10)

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

for r in range(661, 1230):

    link1 = 'https://eshop.wurth.com.br/wurth/b2r/vitrine?No=' + str(r) + '&Nr=AND%28product.siteId%3Awurthb2b2c%2COR%28product.catalogId%3Acatalog100001%29%29&Nrpp=1&Ntt=*'
    try:
        driver.get(link1)
    except:
        Tentando_Conectar
        continue

    time.sleep(1)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    try:
        att = soup.find('div', attrs={'class' : 'lst-categorias subcategorias'})
        linko = att.find('a')['href']
    except:
        Tentando_Conectar

    try:
        driver.get(linko)
    except:
        Tentando_Conectar
        pass

    time.sleep(2)
    soup2 = BeautifulSoup(driver.page_source, "html.parser")

    try:
        name = soup.find('div', attrs={'class': 'desc-categoria'}).get_text().replace('\t', "").replace('\n', "").strip("  ")
    except:
        Tentando_Conectar
        pass
    try:
        desc = str(soup2.find('div', attrs={'class':'infos-produto'}).get_text()).replace('\n', '<br>').replace(('\t', " "))
    except:
        pass
    try:
        tabela = (str(driver.find_element('xpath', '//*[@id="conteudo-dados-produtos"]/div[2]/table/tbody').text).replace('\n', " | ")).replace('| 0', "\n0")
    except:
        pass
    try:
        driver.find_element('xpath', '//*[@id="foto-grande"]').click()
        time.sleep(0.5)
        image = driver.find_element('xpath', '//*[@id="modalFotos"]/div/div/div[1]/div[2]/img').get_attribute('src')
        driver.find_element('xpath', '//*[@id="modalFotos"]/div/div/div[2]/span[3]/button/span[1]').click()
        time.sleep(0.5)
    except:
        pass
    catalogo = ""
    try:
        catalogo = soup2.find('div', attrs={"class":'download-manual pull-left'}).find('a')['href']
    except:
        pass
    try:
        desenho = driver.find_element('xpath', '//*[@id="desenhoTecnico"]/p/img').get_attribute('src')
    except:
        pass
    try:
        desenho2 = driver.find_element('xpath', '//*[@id="desenhoTecnico"]/p[2]/img').get_attribute('src')
    except:
        pass
    try:
        inf_geral = str(driver.find_element('xpath', '//*[@id="infoGeral"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        pass
    try:
        mod_usar = str(driver.find_element('xpath', '//*[@id="modoUsar"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        pass
    try:
        cat = str(soup2.find("div", attrs={'class': 'area-breadcrumb'}).find('ul').get_text).replace("\n", " | ").replace(('\t', " "))
    except:
        pass
    try:
        cuid = str(driver.find_element('xpath', '//*[@id="cuidadosEspeciais"]').text).replace("\n", "<br>").replace(('\t', " "))
    except:
        pass
    try:
        cross = str(driver.find_element('xpath', '//*[@id="carousel-voce-pode-precisar"]/div/div').text).replace('\n', " | ").replace(('\t', " "))
    except:
        pass
    try:
        video = driver.find_element('xpath', '//*[@id="exibeVideo"]').get_attribute('src')
    except:
        pass

    tudo = name + '\t' + desc + '\t' + image + '\t' + catalogo + '\t' + desenho + '\t' + desenho2 + '\t' + inf_geral + '\t' + mod_usar + '\t' + cat.replace('\t',"") + '\t' + cuid + '\t' + cross + '\t' + video + '\t' + linko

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

    print(link1)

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
            pass
        try:
            NOME = driver.find_element('xpath', XPATH2).text
        except:
            pass
        try:
            UNMIN = str((driver.find_element('xpath', XPATH3).text).replace("\n", ",").replace(" ", "")).replace('\t', "")
        except:
            pass


        ESCREVER2 = SKU + '\t' + NOME + '\t' + UNMIN + '\t' + tudo + '\t' + image


        with open('V5__00000000.txt', 'a', encoding='utf-8') as txt:
            txt.write(ESCREVER2 + '\n')
            txt.close()

#driver.close()
