import pandas as pd
#from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv
from seleniumwire import webdriver
import gzip, brotli
from seleniumwire.utils import decode
import base64, random, re
from tabulate import tabulate
from selenium.webdriver.common.action_chains import ActionChains
import subprocess
from datetime import datetime

def Wait(xpath):
    t = True
    v = 0

    xpath_fail_update = '//*[contains(.,"Estamos com um problema temporário com a sua solicitação")]'

    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(10)
            t = True
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_fail_update)))
            raise Exception('A john deere ta desconfiada! ou é erro mesmo... sei la')
        except:
            pass

def special_wait(code):

    xpath_fail = '//*[contains(.,"Nenhum resultado encontrado")]'
    xpath_fail_update = '//*[contains(.,"Estamos com um problema temporário com a sua solicitação")]'
    xpath_another_fail = '//span[@class="partNumber"]'
    xpath_another_fail2 = '//h4[contains(.,"Desculpe-nos! O item que você")]'
    #xpath_sucess = '//*[contains(.,"Resultados (")]'
    xpath_sucess = '//a[@class="ng-star-inserted"]'
    x = 0
    while True:
        x = x + 1
        try:
            # verifica xpath de produtos não encontrados
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_fail)))
            time.sleep(1)
            check = False
            break
        except:
            pass
        try:
            # produtos encontrados
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_sucess)))
            time.sleep(1)
            check = True
            break
        except:
            pass
        try:
            # pagina com produtos sem desenho tecnico
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_another_fail)))
            time.sleep(1)
            check = False
            break
        except:
            pass
        try:
            # pagina com produtos sem desenho tecnico
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_another_fail2)))
            time.sleep(1)
            check = False
            break
        except:
            pass
        try:
            # xpath de pagina temporariamente indisponível
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath_fail_update)))
            print('A john deere ta desconfiada! ou é erro mesmo... sei la')
            time.sleep(3)
            driver.get('https://partscatalog.deere.com/jdrc/search/type/parts/term/' + code)
            time.sleep(20)
        except:
            pass
        if x >= 10:
            check = False
            break

    return check

def goback():

    del driver.requests
    driver.back()
    time.sleep(4)
    driver.back()
    Wait('//a[@class="ng-star-inserted"]')
    li = len(driver.find_element(By.XPATH, '//a[@class="ng-star-inserted"]'))

    try:
        number = random.choice(range(0, li-1))
    except:
        number = 0
    try:
        driver.find_element(By.XPATH, '//a[@class="ng-star-inserted"]')[int(number)].click()
    except:
        driver.find_element(By.XPATH,'//a[@class="ng-star-inserted"]')[0].click()

    Wait('//span[@class="partdescriptiontext"]')

    li2 = len(driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]'))
    try:
        number2 = random.choice(range(0, li2 - 1))
    except:
        number2 = 0
    try:
        driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]')[int(number2)].click()
    except:
        driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]')[0].click()
    time.sleep(5)
    Wait('//canvas[@origin-clean="true"]')


def for_request():

    c1, c2 = False, False

    while c1 == False and c2 == False:

        for request in driver.requests:
            debug = True
            if request.url == 'https://partscatalog.deere.com/jdrc-services/v1/integration/parts':
                body_parts = decode(request.response.body, request.response.headers.get('Content-Encoding', 'identity'))
                body_parts_json = json.loads(body_parts)
                c1 = True

            elif request.url == 'https://partscatalog.deere.com/jdrc-services/v1/sidebyside/sidebysidePage':
                body = decode(request.response.body, request.response.headers.get('Content-Encoding', 'identity'))
                body_json = json.loads(body)
                body_xml = str(body_json['callout'])
                body_xml_list = ' '.join(body_xml[body_xml.find('<callout label='):body_xml.find('</callouts>')].split())
                body_xml_list = body_xml_list.replace('</point>', "").replace('\n', "").replace('\t', "")
                body_xml_list = body_xml_list.replace('<callout label="', "")
                body_xml_list = body_xml_list.replace('"><point', "|point").replace('"> <', "|").replace('"><',"|")
                body_xml_list = body_xml_list.replace('|/callout>','</callout>')

                body_xml_list = body_xml_list.split('</callout>')

                df1 = pd.DataFrame(body_xml_list)
                df1 = df1[0].str.split("|", expand=True)
                df1 = df1.drop_duplicates()
                df1 = df1.sort_values(by=[0])
                #df1[0] = pd.to_numeric(df1[0], errors='ignore', downcast='integer')
                df1 = df1.rename(columns={0: "calloutLabel"})
                df1['calloutLabel'] = df1['calloutLabel'].str.strip()
                df1 = df1.dropna()
                df1['calloutLabel'] = df1['calloutLabel'].astype(str)
                c2 = True
    return df1, body_parts_json, body_json

def url_site(code, driver):

    # simula uma primeira consulta
    driver.get('https://www.deere.com.br/')
    driver.maximize_window()
    time.sleep(3)
    action = ActionChains(driver)

    #move até elemento peças e serviços
    elem_pc_serv = driver.find_element(By.XPATH, '//a[@data-linkid="nav > top > parts-and-service"]')
    action.move_to_element(elem_pc_serv).perform()
    time.sleep(2)

    #clica na aba peças
    driver.find_element(By.XPATH, '//a[@data-linkid="nav > top > parts-and-service > parts"]').click()
    time.sleep(2)

    #clica para a pagina das buscas
    driver.find_element(By.XPATH, '//a[@data-linkid="nav > top > peças"]').click()
    time.sleep(2)

    #busca por número de peça
    drop_xpath = '//span[@id="SBSsearchType"]'
    driver.find_element(By.XPATH, drop_xpath).click()
    time.sleep(1)
    search_xpath = '//a[@name="parts"]'
    driver.find_element(By.XPATH, search_xpath).click()
    time.sleep(1)

    #clica na barra de busca e escreve código
    input_barra1 = '//input[@title="Search Parts"]'
    driver.find_element(By.XPATH, input_barra1).send_keys(code)
    time.sleep(2)
    driver.find_element(By.XPATH, input_barra1).send_keys(Keys.ENTER)
    time.sleep(10)

    #muda para a janela de buscas
    driver.switch_to.window(driver.window_handles[1])
    check = special_wait(code)

    # clica no primeiro produto e depois clica em buscar por novas peças
    element1 = driver.find_elements(By.XPATH, '//a[@class="ng-star-inserted"]')[0]
    driver.execute_script("arguments[0].scrollIntoView();", element1)
    time.sleep(1)
    element1.click()
    time.sleep(5)
    Wait('//body')

    #clica no primeiro código
    element2 = driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]')[0]
    driver.execute_script("arguments[0].scrollIntoView();", element2)
    time.sleep(1)
    element2.click()
    time.sleep(5)
    Wait('//canvas[@origin-clean="true"]')
    driver.find_element(By.XPATH, '//button[contains(.,"Buscar por novas peças")]').click()


def applications(driver, code, sku):

    produto = True
    Wait('//app-search-results/div/div[1]/div/h3')
    n = int(str(driver.find_element(By.XPATH,'//app-search-results/div/div[1]/div/h3').text).replace("Resultados (","").replace(")",""))
    app_list = driver.find_elements(By.XPATH,'//a[@class="ng-star-inserted"]')
    driver.find_element(By.XPATH,'//body').click()
    ver = 0
    while n > len(app_list):
        ver = ver + 1
        driver.find_element(By.XPATH,"//body").send_keys(Keys.PAGE_DOWN), time.sleep(0.5)
        app_list = driver.find_elements(By.XPATH, '//a[@class="ng-star-inserted"]')
        if ver >= 10 and len(app_list) <= 1:
            produto = False
            break
    if produto == True:
        applications = ""
        for app in app_list:
            applications = applications + " | " + str(app.text).replace("\n", ">>>")
        applications = applications[3:len(applications)]

        element1 = driver.find_elements(By.XPATH, '//a[@class="ng-star-inserted"]')[0]
        driver.execute_script("arguments[0].scrollIntoView();", element1)
        time.sleep(1)
        element1.click()
        time.sleep(5)
        Wait('//body')

        # clica no primeiro código
        element2 = driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]')[0]
        driver.execute_script("arguments[0].scrollIntoView();", element2)
        time.sleep(1)
        element2.click()

        time.sleep(5)
        Wait('//canvas[@origin-clean="true"]')
        with open('app.txt', 'a', encoding='utf-8') as txt:
            txt.write(sku + '\t' + code + '\t' + applications + '\n')
            txt.close()
    produto = True
    return produto

def open_driver():
    # abre o webdriver com alguns parametros
    chromepath = open('chromepath.txt', 'r', encoding="utf8").read()
    options = webdriver.ChromeOptions()
    options.add_argument(chromepath)
    driver = webdriver.Chrome(options=options)
    time.sleep(2)
    return driver

def process(driver):

    out = r'Imagens/' + '\\'
    nome_arquivo = "resultado_ultimo_nivel_JohnDeere.txt"
    url_site('14M7066', driver)
    time.sleep(5)

    total = str(len(open('codes.csv', encoding='utf-8').read().split('\n')))

    i = 0
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    with open('codes.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")
        for r in reader:
            i = i + 1
            if i >= n and i < 100000:
                open('contador.txt', 'w', encoding="utf8").write(str(i))
                produto = False

                sku = r[0]

                ct = 0
                # realizar o for até o códgigo ser real ou partir para o proximo sku id
                for code_split in r[1].split(' | '):
                    ct = ct + 1

                    # se o código estiver na lista, passar
                    code_list = open('finded_codes.csv', encoding='utf-8').read().split('\n')
                    if code_split in code_list:
                        produto = False
                        break

                    # clica em buscar por número de peça
                    drop_xpath = '//i[@class="material-icons dropdownIcon white"]'
                    driver.find_elements(By.XPATH, drop_xpath)[1].click()
                    time.sleep(1)
                    search_xpath = '//a[@class="searchOptions"]'
                    driver.find_elements(By.XPATH, search_xpath)[1].click()
                    time.sleep(1)

                    # joga código no input e busca
                    input_barra1 = '//input[@role="searchbox"]'
                    driver.find_element(By.XPATH, input_barra1).clear()
                    time.sleep(1)
                    driver.find_element(By.XPATH, input_barra1).send_keys(code_split)
                    time.sleep(2)
                    driver.find_element(By.XPATH, input_barra1).send_keys(Keys.ENTER)
                    time.sleep(10)

                    # função que verifica se o produto é encontrado no site ou não
                    produto = special_wait(code_split)

                    if produto == True:
                        code = code_split
                        break
                    else:
                        driver.find_element(By.XPATH, '//button[contains(.,"Buscar por novas peças")]').click()
                        time.sleep(2)

                if produto == True:

                    # a função abaixo habilita a a coleta de applicações
                    #applications(driver, code, sku)

                    # este trecho deve ficar ativo somente se a função acima estiver inativa

                    Wait('//app-search-results/div/div[1]/div/h3')
                    element1 = driver.find_elements(By.XPATH, '//a[@class="ng-star-inserted"]')[0]
                    driver.execute_script("arguments[0].scrollIntoView();", element1)
                    time.sleep(3)
                    element1.click()
                    time.sleep(5)
                    Wait('//span[@class="partdescriptiontext"]')

                    # clica no primeiro código
                    element2 = driver.find_elements(By.XPATH, '//span[@class="partdescriptiontext"]')[0]
                    driver.execute_script("arguments[0].scrollIntoView();", element2)
                    time.sleep(1)
                    element2.click()
                    time.sleep(5)
                    Wait('//canvas[@origin-clean="true"]')
                    # fim do trecho sem função application


                    df1, body_parts_json, body_json = for_request()
                    #go = 0
                    #while df1.empty or go >= 10 or df1.shape == (1, 1):
                    #    goback()
                    #    go = go + 1
                    #    df1, body_parts_json, body_json = for_request()

                    #if go >= 10:
                    #    continue

                    if df1.shape == (1, 1):
                        a = 0

                    image = body_json['image']
                    image_name = str(body_json['id']) + ".png"

                    df2 = pd.DataFrame({
                        'Id': [],
                        'partID': [],
                        'partNumber': [],
                        'partDescription': [],
                        'displayPartNumber': [],
                        'calloutLabel': [],
                        'quantity': [],
                        'remarks': []
                    })

                    for data in body_json['partItems']:
                        df2 = df2.append({
                            'IdDesenho': body_json['id'],
                            'Id': data['id'],
                            'partID': data['partID'],
                            'partNumber': data['partNumber'],
                            'partDescription': data['partDescription'],
                            'displayPartNumber': data['displayPartNumber'],
                            'calloutLabel': data['calloutLabel'],
                            'quantity': data['quantity'],
                            'remarks': data['remarks'],
                            'extraColumns': data['extraColumns']
                        }, ignore_index=True).astype(str)

                    df2['calloutLabel'] = df2['calloutLabel'].astype(str)

                    df3 = pd.DataFrame({
                        'partNumber': [],
                        'ingDesc': [],
                        'packageLength': [],
                        'packageWeight': []
                    })

                    for data in body_parts_json:
                        try:
                            df3 = df3.append({
                                'partNumber': data['partBasicInfo']['partNumber'],
                                'ingDesc': data['partBasicInfo']['partDescription'],
                                'packageLength': data['partShippingInfo']['packageLength'],
                                'packageWeight': data['partShippingInfo']['packageWeight']
                            }, ignore_index=True).astype(str)
                        except:
                            pass

                    sys_tree = driver.find_elements(By.XPATH, '//a[@class="section withlink ng-star-inserted"]')
                    size_sys_tree = len(sys_tree)

                    tree = ""
                    c = 0
                    for st in sys_tree:
                        c = c + 1
                        if c >= size_sys_tree/2:
                            tree = tree + " > " + st.text
                    tree = tree[6:]

                    categoria_n2 = str(driver.find_elements(By.XPATH, '//h3[@class="pageTitle"]')[1].text).replace('expand_more',"")

                    df23 = pd.merge(df2, df3, on='partNumber')
                    df_final = df1.merge(df23, on="calloutLabel")

                    if df1.shape == (1, 1):
                        df23.insert(0, "calloutLabel", df23.pop("calloutLabel"))
                        df_final = df23
                        df_final.insert(loc=1, column="1", value="")


                    df_final['Arvore de sistemas'] = tree
                    df_final['Categoria N2'] = categoria_n2
                    df_final.to_csv("extracao_john.csv", mode='a', sep='\t')
                    del driver.requests

                    with open(out + image_name, "wb") as fh:
                        fh.write(base64.b64decode(image))
                        fh.close()

                    with open('Encontrados.txt', 'a', encoding='utf-8') as writer:
                        writer.write(str(i) + " de " + total + " | SKUID:" + sku + " | Código Encontrado: " + code + ' | ' + str(datetime.now()) + '\n')
                        writer.close()

                    finded_code_df = df_final['partNumber']
                    finded_code_df.to_csv("finded_codes.csv", mode='a', sep='\t', header=False, index=False)

                    print(str(i) + " de " + total + " | SKUID:" + sku + " | Código Encontrado: " + code + ' | ' + str(datetime.now()))
                    driver.find_element(By.XPATH, '//button[contains(.,"Buscar por novas peças")]').click()
                    time.sleep(4)

                else:
                    driver.find_element(By.XPATH, '//button[contains(.,"Buscar por novas peças")]').click()
                    time.sleep(2)


if __name__ == "__main__":


    while True:
        try:
            driver = open_driver()
            process(driver)
            break
        except Exception as e:
            print(e)
            n = int(open('contador.txt', 'r', encoding="utf8").read())
            n = n - 1
            open('contador.txt', 'w', encoding="utf8").write(str(n))
            try:
                driver.switch_to.window(driver.window_handles[1])
                driver.close()
            except:
                pass
            try:
                driver.switch_to.window(driver.window_handles[0])
                driver.close()
            except:
                pass
