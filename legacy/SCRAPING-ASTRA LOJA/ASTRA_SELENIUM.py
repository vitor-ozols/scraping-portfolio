from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, datetime
from tabulate import tabulate
import pandas as pd
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
import requests

driver = webdriver.Chrome()
driver.maximize_window()
link1 = 'https://loja.astra-sa.com/buscapagina?PS=50&sl=d886540c-65e5-4360-9003-b6f90136adcf&cc=12&sm=0&PageNumber='
x = 0
for r in range(0, 32):
    driver.get(link1 + str(r))
    soup = BeautifulSoup(driver.page_source, 'lxml')
    i = 0
    for rr in soup.find_all('h2', attrs={'class':'e-product__name'}):
        x = x + 1
        if x >= 1:
            print(str(x))
            link2 = rr.find('a')['href']
            driver.get(link2)
            time.sleep(3)

            code = ""
            name = ""
            cor = ""
            desc = ""
            carc = ""
            espc = ""
            image = ""
            ean = ""
            i = i + 1

            q = 0

            for q_cor in range(1, 150):
                try:
                    teste = driver.find_element('xpath',
                        '/html/body/main/section[1]/div/div[3]/div[3]/div/ul/li[2]/span/label[' + str(q_cor) + ']').text
                    q = q + 1
                except:
                    pass

            for rrr in range (1, int(q+1)):
                try:
                    xpath_cor = '/html/body/main/section[1]/div/div[3]/div[3]/div/ul/li[2]/span/label[' + str(rrr) + ']'
                    element = driver.find_element('xpath', xpath_cor)
                    webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
                    time.sleep(3)
                except:
                    driver.refresh()
                    time.sleep(5)
                    xpath_cor = '/html/body/main/section[1]/div/div[3]/div[3]/div/ul/li[2]/span/label[' + str(rrr) + ']'
                    element = driver.find_element('xpath', xpath_cor)
                    webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
                    time.sleep(3)

                soup = BeautifulSoup(driver.page_source, 'lxml')

                try:
                    cor = str(driver.find_element('xpath', xpath_cor).text).replace('\n', " | ")
                except:
                    cor = ""
                    pass
                try:
                    code = driver.find_element('xpath', '/html/body/main/section[1]/div/div[3]/div[2]/div').text
                except:
                    code = ""
                    pass
                try:
                    name = driver.find_element('xpath', '/html/body/main/section[1]/div/div[3]/div[1]/h1/div').text
                except:
                    name = ""
                    pass
                try:
                    desc = driver.find_element('xpath', '//*[@id="info-descricao"]/div/div').text
                except:
                    desc = ""
                    pass
                try:
                    driver.find_element('xpath', '//*[@id="info-especificacao"]/h2').click()
                except:
                    pass
                time.sleep(0.5)
                try:
                    carc = str(driver.find_element('xpath',
                        '//*[@id="caracteristicas"]/table[1]/tbody/tr[15]/td').text).replace('\n', ";<br>- ")
                except:
                    carc = ""
                    pass
                try:
                    driver.find_element('xpath', '//*[@id="info-recomendacoes"]/h2').click()
                except:
                    pass
                time.sleep(0.5)

                driver.find_element('xpath', '//*[@id="info-informacoes"]/h2').click()
                time.sleep(0.5)
                try:
                    tabela = pd.read_html(driver.page_source)[0]
                    tabela_concat = tabela[0] + ": " + tabela[1]
                except:
                    pass

                #   tabela_str = tabela_concat.to_string(header=False, index=False)
                try:
                    espc = (str(tabulate(tabela_concat, headers='keys', tablefmt="pipe")).partition('\n')[0].replace(
                        '|    | ', "").replace('   | ', " | "))
                except:
                    espc = ""
                    pass
                image = ''
                for imagem in soup.find_all('a', attrs={'id': 'botaoZoom'}):
                    try:
                        imageTemp = imagem['zoom']
                        if image == '':
                            image = str(imageTemp)
                        else:
                            image = image + ' | ' + str(imageTemp)
                    except:
                        pass

                for r in soup.find_all('script'):
                    try:
                        if 'productEans' in str(r.get_text):
                            data = str(r).replace('<script>\nvtex.events.addData(', '')
                            data = data.replace(');\n</script>', '')
                            data = json.loads(data)
                    except:
                        data = ""
                        pass

                try:
                    ean = data['productEans'][int(rrr)-1]
                except:
                    ean = ""
                    pass

                escrever = code + '\t' + ean + '\t' + name + '\t' + cor +'\t' + desc + '\t' + carc + '\t' + espc + '\t' + image + '\t' + link2

                #print(escrever)

                print("PAGINA: " + str(x) + " de 10 | PRODUTO: " + str(i) + " de 50 | " + "GRADE: " + str(rrr) + " de " + str(q) + " | "+ str(datetime.datetime.now()))

                element2 = driver.find_element('xpath', '//*[@id="info-descricao"]/h2')
                webdriver.ActionChains(driver).move_to_element(element2).click(element2).perform()
                with open('ASTRA_novo.txt', 'a', encoding='utf-8') as txt:
                    txt.write(escrever + '\n')
                    txt.close()

                driver.find_element('xpath', '/html').send_keys(Keys.HOME)
                time.sleep(1)
