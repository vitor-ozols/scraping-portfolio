import csv
from selenium import webdriver
import time
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import pandas as pd

def limpar(Variavel):
    Variavel = str(Variavel).replace("Á","a").replace("á","a").replace("-"," ").replace("Â","a").replace("À","a").replace("Å","a").replace("Ã","a").replace("È","e").replace("Ë","e").replace("é","e").replace("è","e").replace("ë","e").replace("Í","i").replace("Î","i").replace("Ì","i").replace("í","i").replace("ì","i").replace("î","i").replace("ô","o").replace("Ò","o").replace("Õ","o").replace("Ö","o").replace("ó","o").replace("ò","o").replace("õ","o").replace("Ç","c").replace("Ñ","n").replace("Ý","y").replace("ú","u").replace("ù","u").replace("Ú","u").replace("Ù","u").replace("Ü","u").replace("ü","u")
    return Variavel

def start():
    with open('lista_link.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")
        #total = len(list(reader))
        progresso = 0
        n = int(open('contador.txt', 'r', encoding="utf8").read())
        for r in reader:
            progresso = progresso + 1
            if progresso >= n:
                open('contador.txt', 'w', encoding="utf8").write(str(progresso))

                print("Estamos consultado a linha: " + str(progresso))
                driver.find_element('xpath', '//*[@id="gh-ac"]').clear()
                time.sleep(0.5)
                driver.find_element('xpath', '//*[@id="gh-ac"]').send_keys(r[2])
                time.sleep(0.1)
                driver.find_element('xpath', '//*[@id="gh-ac"]').send_keys(' ')
                time.sleep(0.1)
                driver.find_element('xpath', '//*[@id="gh-ac"]').send_keys(r[1])
                time.sleep(0.1)
                driver.find_element('xpath', '//*[@id="gh-ac"]').send_keys(Keys.ENTER)
                time.sleep(4)
                pagination(r, progresso)
            else:
                pass

def pagination(r, progresso):
    falso = False
    while falso == False:
        #numero_da_besta = 'qpm350001316 mercedes'
        links = driver.find_elements('xpath', '//*[@id="srp-river-results"]/ul/li[*]/div/div[2]/a')
        contador = 0
        len_links = len(links)
        limit_pages = 5
        if len_links == 0:
            falso = True
            break
        if len_links < limit_pages:
            limit_pages = len_links
        for rr in links:
            contador = contador + 1
            if contador == limit_pages:
                falso = True
                break
            link = rr.get_attribute('href')
            # função para abrir nova guia no navegador
            driver.execute_script("window.open('');")
            # função para operar a guia nova
            driver.switch_to.window(driver.window_handles[1])
            driver.get(str(link))
            time.sleep(3)
            # função para coletar script html da pagina do produto
            html_ml = driver.find_element('xpath', 'html').text
            # transfor o titulo em minuculo para verificação no if abaixo

            # tranformar todas variáveis do driver.find_elements em vazias pelo try/except, se não da erro

            try:
                nome = str(driver.find_element('xpath', '//h1').text).lower()
                nome = limpar(nome)
            except:
                nome = ""
                pass

            '''
            Xpath by elmentS pois se trata de um grupo de URLS,
            o for loop concatena as imagens com | seprado por prioridades
            '''

            im = ""
            for n in range(0, 20):
                try:
                    i = str(driver.find_elements('xpath', '//img[@index="' + str(n) + '"]')[0].get_attribute(
                        'src')).replace('s-l64.', 's-l600.')
                    im = im + " | " + i
                except:
                    break

            im = str(im).replace('\n', "<br>")

            if im == "":
                try:
                    im = str(
                        driver.find_element('xpath', '//div[@id="mainImgHldr"]//img[@itemprop="image"]').get_attribute(
                            'src')).replace('/s-l300.j', '/s-l600.j')
                except:
                    im = ""

            head = ""
            dff = ""

            # xpaths com as informações do produto
            try:
                titulo = str(driver.find_element('xpath', '//h1').text).replace('\n', "<br>")
            except:
                titulo = ""
                pass
            try:
                descricao = str(driver.find_element('xpath', '//p[@class="ui-pdp-description__content"]').text).replace(
                    '\n', "<br>")
            except:
                descricao = ""
                pass

            escrever = str(r[0]) + '\t' + str(r[1]) + '\t' + str(r[2]) + '\t' + titulo + '\t' + im + '\t' + str(driver.current_url)

            # condições de verificação de produto
            if str(html_ml).find(r[1]) > -1 and str(html_ml).find(r[2]) > -1 and nome.find('+') == -1 and nome.find('kit') == -1:
                print(str(progresso) + " ok!")
                # condições para quenrar o while
                falso = True
                with open('Resultado-Ebay.txt', 'a', encoding="utf-8") as txt:
                    txt.write(escrever + "\n")
                    txt.close()

                # fecha a guia e volta a guia anterior (pagina de busca)
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                time.sleep(2)

                break

            # fecha a guia e volta a guia anterior (pagina de busca)
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            time.sleep(2)

        # Caso o produto seja encontrado, quebrar o loop
        if falso == True:
            break
        time.sleep(3)

def applications():
    try:
        dff = pd.DataFrame()
        while True:
            xpath1 = '//div[@id="w1-30dctbl"]'
            element1 = driver.find_element('xpath', xpath1)
            webdriver.ActionChains(driver).move_to_element(element1).perform()
            tabela_compat = driver.find_element('xpath', '//div[@id="w1-30dctbl"]').get_attribute('innerHTML')
            soup = BeautifulSoup(tabela_compat, 'html.parser')
            df = pd.read_html(str(soup))[0]
            dff = pd.concat([dff, df])
            dff['Year'] = dff['Year'].astype(str)
            try:
                xpath = '//u[@class="pg-ur"]'
                element = driver.find_element('xpath', xpath)
                webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
                # print('clicou pagina')
                time.sleep(2)
            except:
                break
        head = str(list(df.columns)).replace('\n', "<br>")
        dff = str(dff.values.tolist()).replace('\n', "<br>")
    except:
        head = ""
        dff = ""
        pass
    return head, dff

if __name__ == "__main__":
    driver = webdriver.Chrome()
    driver.get('https://www.ebay.com/')
    while True:
        try:
            start()
            break
        except:
            try:
                driver.close()
                time.sleep(60)
                driver = webdriver.Chrome()
                driver.get('https://www.ebay.com/')
                start()
                break
            except:
                pass

    driver.close()
