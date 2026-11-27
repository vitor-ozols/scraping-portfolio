from os import environ as _legacy_environ
from bs4 import BeautifulSoup
#from selenium import webdriver
from seleniumwire import webdriver
import time, re, csv, os, sys, datetime, random, requests, json, math
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image, ImageDraw
from pathlib import Path
import urllib.request
import pathlib


delay = 25
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
nome_csv_codigos = 'chassi.csv'
nome_e_data = 'teste-22-04-2022'
nome_arquivo_resultado = 'resultado-'+nome_e_data+'.txt'
nome_arquivo_json = 'json-'+nome_e_data+'.txt'
nome_arquivo_evolucao = 'evolucao-'+nome_e_data+'.txt'
nome_arquivo_n1_nao_feito = 'n1_nao_feito-'+nome_e_data+'.txt'
nome_todas_n1 = 'todas_n1.txt'
pasta_arq_img_sem_bolinha = r'C:\Users\example-user\Pictures\mercedes_tec\sem bolinha' + '\\'


def espera(xp, t_max=20):
    c = 0
    while True:
        if c >= t_max:
            driver.refresh()
            break
        try:
            time.sleep(0.2)
            t = driver.find_element('xpath', xp)
            time.sleep(0.2)
            break
        except:
            time.sleep(0.8)
            c += 1
            pass


def aceitar_cookies():
    try:
        time.sleep(0.3)
        xpath = "//button[contains(text(),'Aceitar tudo')]"
        driver.find_element(By.XPATH, xpath).click()
    except:
        pass
    try:
        time.sleep(0.3)
        xpath = "//button[contains(text(),'Aceitar todos')]"
        driver.find_element(By.XPATH, xpath).click()
    except:
        pass
    try:
        time.sleep(0.3)
        driver.find_element(By.XPATH, '/html/body/div[3]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
    except:
        pass


def iniciar():
    done_i = False
    multiplicador_time = 1
    while done_i == False:
        try:
            driver.get('https://www.google.com.br/')
            try:
                driver.maximize_window()
            except:
                pass
            time.sleep(2*multiplicador_time)
            driver.get('https://portal.example.invalid/home/')
            time.sleep(2*multiplicador_time)
            # Aceitar cookies - tentativa 1
            aceitar_cookies()
            time.sleep(2*multiplicador_time)
            try:
                driver.find_element('xpath', '//button[contains(.,"Acessar")]').click()
                time.sleep(2*multiplicador_time)
            except:
                time.sleep(3*multiplicador_time)
                pass
                #pass
            aceitar_cookies()
            try:
                driver.find_element('xpath', '//*[@id="userid"]').clear()
                driver.find_element('xpath', '//*[@id="userid"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
                time.sleep(1*multiplicador_time)
                driver.find_element('xpath', '//*[@id="next-btn"]').click()
                time.sleep(2*multiplicador_time)
            except:
                pass
            aceitar_cookies()
            try:
                driver.find_element('xpath', '//input[@id="password"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_2'])
                time.sleep(1 * multiplicador_time)
            except:
                pass
            try:
                driver.find_element('xpath', '//button[contains(.,"Iniciar sessão")]').click()
                time.sleep(3 * multiplicador_time)
            except:
                pass
            aceitar_cookies()
            try:
                # Tentará abrir página do buscado -> novo método
                driver.get('https://portal.example.invalid/xhpi/')
                time.sleep(5*multiplicador_time)
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/div/app-tiles/div[2]/div[1]/app-tile').click()
            except:
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/app-tiles/div[2]/div[1]/app-tile').click()
                pass
            try:
                driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
            except:
                pass
            try: # tentar fechar aviso de linguagem
                driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
            except:
                pass
            temp = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="identtext"]')))
            # Aceitar cookies - tentativa 2
            try:
                driver.find_element(By.XPATH, '/html/body/div[3]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
                time.sleep(2 * multiplicador_time)
            except:
                pass
            del driver.requests
            done_i = True
        except Exception as e:
            multiplicador_time += 1
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: Erro em "Iniciar/logar" - Aumentaremos o time sleep ' + str(datetime.datetime.now()))
            pass


def forced_go_pg_search():
    done_i = False
    tentativa_pg = 0
    while done_i == False:
        tentativa_pg += 1
        # Tenta abrir a página de pesquisa
        try:
            driver.get('https://portal.example.invalid/xhpi/')
            time.sleep(4*tentativa_pg)
            temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//*[@id="identtext"]')))
            done_i = True
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: erro página pesquisa, tentará re-logar (iniciar) ' + str(datetime.datetime.now()))
            # No caso de erro -> forçar a ida a página de pesquisa
            iniciar()
            pass



def extrair_dados_json(data):
    dict_dados = {'rowId': '','partNumberFormatted': '','partNumberNormalized': '','partName': '','partContext': '','calloutId': '','colorInfoMissing': '','partOfBuildingKit': '','buildingKitReferences': '','buildingKit': '','saaValidity': '','description': '','plainOptionalParts': '','optionalParts': '','drt': '','quantity': '', 'replacement': ''}
    try:
        done = False
        contador_json = 1
        while done == False:
            contador_json += 1
            for request in driver.requests:
                try:
                    if 'https://portal.example.invalid/xhpi/api/iparts/parts?body=' in request.url:
                        data['url_json'] = str(request.url)
                        dados = json.loads(request.response.body)
                        with open(nome_arquivo_json, mode='a', encoding='utf-8') as txt_json:
                            txt_json.write(data['chassi'] + '\t' + str(dados) + '\n')
                            txt_json.close()
                        try:
                            temp = dados['parts']
                        except:
                            temp = range(1)
                            pass
                        for part in temp:
                            for nome_campo in dict_dados.keys():
                                try:
                                    data[nome_campo] = str(part[nome_campo]).replace('\n', ' ')
                                except:
                                    data[nome_campo] = ''
                                    pass
                            try:
                                temp = dados['images']
                            except:
                                temp = range(1)
                                pass
                            # analisa a imagem daquele determinada peça
                            for image in temp:
                                try:
                                    data['image_href'] = image['href']
                                except:
                                    data['image_href'] = ''
                                    pass
                                data['x'] = ''
                                data['y'] = ''
                                data['left'] = ''
                                data['top'] = ''
                                data['width'] = ''
                                data['height'] = ''
                                try:
                                    for collout in image['callouts']:
                                        try:
                                            if collout['id'] == data['calloutId']:
                                                try:
                                                    data['x'] = data['x'] + ' | ' + str(collout['x'])
                                                    data['y'] = data['y'] + ' | ' + str(collout['y'])
                                                    data['left'] = data['left'] + ' | ' + str(collout['left'])
                                                    data['top'] = data['top'] + ' | ' + str(collout['top'])
                                                    data['width'] = data['width'] + ' | ' + str(collout['width'])
                                                    data['height'] = data['height'] + ' | ' + str(collout['height'])
                                                except:
                                                    pass
                                        except:
                                            pass
                                except:
                                    pass
                                done = True
                                # Escreve um resultado para cada combinação part x imagem, mesmo que não contenha imagem
                                if not (os.path.isfile(nome_arquivo_resultado)):
                                    with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                                        text_write = (str('\t'.join(list(data.keys()))))
                                        txt.write(text_write + '\n')
                                        txt.close()
                                with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                                    txt.write(str('\t'.join(list(data.values()))) + '\n')
                                    txt.close()
                        try:
                            for image in dados['images']:
                                try:
                                    baixar_img_tec('https://portal.example.invalid/iPartsWebservice'+image['href'])
                                except:
                                    pass
                        except:
                            pass
                except:
                    continue
            if contador_json >= 5:
                done = True
                with open('erros_get_json.txt', mode='a', encoding='utf-8') as txt_e:
                    txt_e.write(str('\t'.join(list(data.values()))) + '\n')
                    txt_e.close()
            if done == False:
                time.sleep(2)
        del driver.requests

    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/3: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
        print('Erro 2/3: Erro em - extrair_dados_json ' + str(datetime.datetime.now()))
        print('Erro 3/3: ' + str(e))
        pass



def tenta_ocultar_top_5_cat():
    try:
        for tag_i in driver.find_elements(By.TAG_NAME, 'i'):
            try:
                if 'rc-i-line-sort-up' in tag_i.get_attribute('class'):
                    tag_i.click()
                    time.sleep(1)
                    return
            except:
                pass
    except:
        pass


def espera_selected_in_class(xp, t_max=20):
    c = 0
    while True:
        if c >= t_max:
            try:
                driver.find_element('xpath', xp).click()
                time.sleep(1)
            except:
                pass
            # print('Erro em esperar xpath ficar selecionado')
            break
        try:
            time.sleep(0.2)
            if 'selected' in driver.find_element('xpath', xp).get_attribute('class'):
                time.sleep(0.2)
                return
            break
        except:
            time.sleep(0.8)
            c += 1
            pass


def erro_o_numero_da_peca():
    try:  # Verificar se aparece a msg de erro "O número da peça..."
        if 'número' in driver.find_element('xpath', '/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div/p').text:
            driver.get('https://portal.example.invalid/xhpi/')
            xpath = '//*[@id="partnumber"]'
            espera(xp=xpath)
            time.sleep(0.5)
    except:
        pass


def tentar_fechar_aviso_linguagem():
    try:  # tentar fechar aviso de linguagem
        driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
    except:
        pass


def n1_valido(xpath, i_cat_1, str_chassi):
    pular_f = False
    try:
        if 'Materiais de pintura e operação' in driver.find_element(By.XPATH, xpath).get_attribute('title') or \
                'Pacotes' in driver.find_element(By.XPATH, xpath).get_attribute('title'):
            pular_f = True
    except:
        pass
    try:
        if driver.find_element(By.XPATH, xpath).text == '':
            pular_f = True
    except:
        pass
    if pular_f:
        try:
            title = driver.find_element('xpath', xpath).get_attribute('title')
        except:
            title = ''
            pass
        with open(nome_arquivo_n1_nao_feito, encoding='utf-8', mode='a') as txt_n1_nf:
            txt_n1_nf.write(str_chassi[0] + '\t' + str(i_cat_1 + 1) + '\t' + title + '\n')
            txt_n1_nf.close()
    return pular_f


def escrever_todas_n1(chassi):
    data_etn1 = {'Chassi': '', 'i': '', 'nome_n1': '', 'titulo_n1': '', 'horario': ''}
    data_etn1['Chassi'] = str(chassi)
    data_etn1['horario'] = str(datetime.datetime.now())
    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li'  # xpath da primeira n1
    espera(xp=xpath)
    time.sleep(1)
    qtd_n1 = len(driver.find_elements(By.XPATH, xpath))
    for i_cat_1 in range(qtd_n1):
        data_etn1['i'] = str(i_cat_1 + 1)
        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']'
        try:
            data_etn1['nome_n1'] = driver.find_element(By.XPATH, xpath).text.replace('\n', ' ')
        except:
            data_etn1['nome_n1'] = ''
            pass
        try:
            data_etn1['titulo_n1'] = driver.find_element('xpath', xpath).get_attribute('title')
        except:
            data_etn1['titulo_n1'] = ''
            pass
        if not (os.path.isfile(nome_todas_n1)):
            with open(nome_todas_n1, 'a', encoding='utf-8') as txt:
                text_write = (str('\t'.join(list(data_etn1.keys()))))
                txt.write(text_write + '\n')
                txt.close()
        with open(nome_todas_n1, 'a', encoding='utf-8') as txt:
            txt.write(str('\t'.join(list(data_etn1.values()))) + '\n')
            txt.close()


def pegar_codigos_aplicados_ao_chassi(str_chassi, i):
    try: #
        driver.get('https://portal.example.invalid/xhpi/')
        data = {}
        erro_o_numero_da_peca() # Verificar se aparece a msg de erro "O número da peça..."
        tentar_fechar_aviso_linguagem()  # tentar fechar aviso de linguagem
        aceitar_cookies() # Aceitar cookies - tentativa 1
        xpath = '//*[@id="partnumber"]' # campo código
        espera(xp=xpath)
        driver.find_element(By.XPATH, xpath).clear() # Limpa campo código
        time.sleep(0.4)
        xpath = '//*[@id="identtext"]' # campo chassi
        driver.find_element(By.XPATH, xpath).clear() # Limpa campo chassi
        time.sleep(0.4)
        driver.find_element(By.XPATH, xpath).send_keys(str_chassi[0]) # escreve chassi
        time.sleep(0.4)
        xpath = '//*[@id="identtext"]' # botão pesquisar
        driver.find_element(By.XPATH, xpath).send_keys(Keys.ENTER) # escreve chassi
        time.sleep(0.4)
        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[1]/app-kg-selection/div/div/ul[3]/li/span' # Aguarda texto "Grupos principais"
        espera(xp=xpath)
        tenta_fechar_a_nova_janela()
        data['chassi'] = str_chassi[0]

        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li' # xpath da primeira n1
        espera(xp=xpath)
        time.sleep(1)
        qtd_n1 = len(driver.find_elements(By.XPATH, xpath))
        escrever_todas_n1(str_chassi[0])
        for i_cat_1 in range(qtd_n1):
            time.sleep(3)
            xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']' # xpath n1
            pular = n1_valido(xpath, i_cat_1, str_chassi)
            if pular:
                continue

            xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']/span/span'
            if len(driver.find_elements(By.XPATH, xpath)) == 0:
                qtd_aggs = 1
            else:
                qtd_aggs = len(driver.find_elements(By.XPATH, xpath))

            for i_aggs in range(qtd_aggs):

                while True: # loop infinito até clicar na N1
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']/span'  # xpath n1
                    espera(xp=xpath)
                    driver.find_element(By.XPATH, xpath).click()
                    time.sleep(1)
                    if qtd_aggs > 1 or i_aggs > 1:
                        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']/span/span[' + str(i_aggs + 1) + ']' # xpath n1
                        espera(xp=xpath)
                        driver.find_element(By.XPATH, xpath).click()
                        time.sleep(1)
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']'  # xpath n1
                    espera(xp=xpath)
                    if 'active' in driver.find_element('xpath', xpath).get_attribute('class'):
                        break

            data['categoria_n1'] = driver.find_element(By.XPATH, xpath).text.replace('\n', ' ')

            driver.find_element(By.XPATH, xpath).click()
            time.sleep(3)

            tenta_ocultar_top_5_cat()

            xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[1]/app-kg-selection/div/div/ul[4]/li'
            espera(xp=xpath)
            qtd_n2 = len(driver.find_elements(By.XPATH, xpath))
            for i_cat_2 in range(qtd_n2):
                time.sleep(2)
                tenta_ocultar_top_5_cat()
                xpath = '//app-kg-selection/div/div/ul[4]/li[' + str(i_cat_2 + 1) + ']'
                if len(driver.find_elements(By.XPATH, xpath)) == 0:
                    xpath = '//app-kg-selection/div/div/ul[4]/li[' + str(i_cat_2 + 1) + ']'
                try:
                    tenta_ocultar_top_5_cat()
                    espera(xp=xpath)
                    time.sleep(0.4)
                    data['categoria_n2'] = driver.find_element(By.XPATH, xpath).text.replace('\n', ' ')
                    driver.find_element(By.XPATH, xpath).click()
                    espera_selected_in_class(xp=xpath)
                except:
                    driver.get('https://portal.example.invalid/xhpi/navigate;bm=' + str_chassi[0])
                    espera(xp=xpath)
                    time.sleep(0.4)
                    # clica no n1
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li[' + str(i_cat_1 + 1) + ']'
                    time.sleep(1.4)
                    espera(xp=xpath)
                    driver.find_element(By.XPATH, xpath).click()
                    time.sleep(1.4)
                    # clica no n2
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[1]/app-kg-selection/div/div/ul[4]/li[' + str(i_cat_2 + 1) + ']'
                    if len(driver.find_elements(By.XPATH, xpath)) == 0:
                        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[1]/app-kg-selection/div/div/ul[4]/li[' + str(i_cat_2 + 1) + ']'
                    espera(xp=xpath)
                    data['categoria_n2'] = driver.find_element(By.XPATH, xpath).text.replace('\n', ' ')
                    driver.find_element(By.XPATH, xpath).click()
                    espera_selected_in_class(xp=xpath)
                    try:  # tentar fechar aviso de linguagem
                        driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
                    except:
                        pass
                    pass
                time.sleep(1.5)
                # tenta clicar em Fechar notas
                try:
                    xpath = '/html/body/ngb-modal-window/div/div/app-create-note-dialog/form/app-dialog-header/div/button'
                    driver.find_element(By.XPATH, xpath).click()
                except:
                    pass

                #time.sleep(3)

                # tenta clickar em um desenho técnico, para páginas que abrem com o desenho fechado
                try: # xpath do primeiro desenho, cairá no except se já vier clicado
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[2]/div[2]/div/app-tuselection/div/div[2]/ul/li[1]/ul/li[1]'
                    driver.find_element(By.XPATH, xpath).click()
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[2]/app-parts-list/div[1]' # xpath do cabeçalho da lista de códigos
                    espera(xp=xpath)
                    time.sleep(0.4)
                except:
                    pass
                tenta_ocultar_top_5_cat()
                xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[2]/div/app-tuselection/ng-scrollbar/div/div/div/div/div/ul/li[*]/div/span[1]'
                espera(xp=xpath)
                qtd_n3 = len(driver.find_elements(By.XPATH, xpath))
                for i_cat_3 in range(qtd_n3):
                    # xpath da primeira categoria de nivel 3
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[2]/div/app-tuselection/ng-scrollbar/div/div/div/div/div/ul/li[' + str(i_cat_3 + 1) + ']'
                    espera(xp=xpath)
                    data['categoria_n3'] = driver.find_element(By.XPATH, xpath).text.replace('\n', ' ')
                    data['url_xentry'] = driver.current_url
                    temp = str(str_chassi[0]) + ' i - ' + str(i) + ' - N1:' + str(i_cat_1+1) + '/' + str(qtd_n1) + '- N2: ' + str(i_cat_2+1) + '/' + str(qtd_n2) + '-N3: ' + str(i_cat_3+1) + '/' + str(qtd_n3) + ' - ' + str(datetime.datetime.now()) + '\t' + '\t'.join(data.values())
                    escrever_evolucao(temp)
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[2]/div/app-tuselection/ng-scrollbar/div/div/div/div/div/ul/li[' + str(i_cat_3 + 1) + ']/ul/li[' + str(1) + ']'
                    try:
                        espera(xp=xpath)
                        driver.find_element(By.XPATH, xpath).click()
                        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[2]/div/app-tuselection/ng-scrollbar/div/div/div/div/div/ul/li[' + str(i_cat_3 + 1) + ']/ul/li[' + str(1) + ']/img'
                        espera_selected_in_class(xp=xpath)
                        time.sleep(0.5)
                        tenta_ocultar_top_5_cat()
                    except:
                        print('Erro ' + temp)
                        continue
                    temp = str(str_chassi[0]) + ' i - ' + str(i) + ' - N1:' + str(i_cat_1+1) + '/' + str(qtd_n1) + '- N2: ' + str(i_cat_2+1) + '/' + str(qtd_n2) + '-N3: ' + str(i_cat_3+1) + '/' + str(qtd_n3) + ' - ' + str(datetime.datetime.now())
                    print(temp)
                    time.sleep(random.randint(2, 20))
                    extrair_dados_json(data)
                    del driver.requests
                    tenta_ocultar_top_5_cat()


                    qtd_n3 = len(driver.find_elements(By.XPATH, xpath))
                    for i_cat_3 in range(qtd_n3):
                        xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[2]/div/app-tuselection/ng-scrollbar/div/div/div/div/div/ul/li[' + str(qtd_n2 + 1) + ']/ul/li[' + str(qtd_n3 + 1) + ']/img'
                        data['categoria_n3'] = str(qtd_n3 + 1)
                        data['url_miniatura_img'] = driver.find_element(By.XPATH, xpath).get_attribute('src')
                        driver.find_element(By.XPATH, xpath).click()
                        time.sleep(1)
                        break


        return True
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]) + ' - Tentará ir para forced_go_pg_search e re-iniciará a pesquisa')
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
        forced_go_pg_search()
        return False


def escrever_evolucao(texto):
    try:
        with open(nome_arquivo_evolucao, mode='a', encoding='utf-8') as txt_ev:
            txt_ev.write(texto + '\n')
            txt_ev.close()
    except:
        pass



def baixar_img_tec(url):
    filename = Path(pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
    try:
        if (os.path.isfile(filename)):
            return
    except:
        pass
    # baixar imagem técnica
    try:
        #name_req = url.split('/')[-1] + '.png'
        cookies = driver.get_cookies()
        # s = requests.Session()
        SendCookies = {}
        for cookie in cookies:
            SendCookies[cookie['name']] = cookie['value']
        try:
            response = requests.get(url, headers=headers, cookies=SendCookies)
            filename.write_bytes(response.content)
        except:
            urllib.request.urlretrieve(url, pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
            # print('Realizado por urllib.request.urlretrieve ' + str(data['linkimage']))
            pass
    except:
        pass


def tenta_fechar_a_nova_janela():
    try:
        driver.switch_to.window(driver.window_handles[1])
        driver.close()
        driver.switch_to.window(driver.window_handles[0])
    except:
        pass


def pausas_aleatorias_e_horario_comercial(contador, limite_banheiro_f):
    while True:
        # Verifica pausa de banheiro a cada xxx consultas
        if str(datetime.date.today().isoweekday()) == '6':
            if datetime.datetime.strptime("07:00:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("14:50:00", "%X").time():
                break
        if str(datetime.date.today().isoweekday()) == '7':
            # Pausa aleatória entre 10 e 20 minutos
            time.sleep(random.randint(10 * 60, 20 * 60))
            continue
        if contador % limite_banheiro_f == 0:
            t_s = random.randint(6 * 60, 12 * 60)
            print("Pausa de banheiro de " + str(int(t_s / 60)) + ' minutos - Após ' + str(limite_banheiro_f) + ' consultas')
            time.sleep(t_s)
            limite_banheiro_f = random.randint(1, 3)
            print("Novo limite banheiro é de " + str(limite_banheiro_f) + ' consultas')
        # Verifica horário comercial
        if datetime.datetime.strptime("07:30:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("11:50:00", "%X").time():
            break
        # Pausa para almoço -> 52 a 75 minutos
        elif datetime.datetime.strptime("11:50:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("12:30:00", "%X").time():
            t_s = random.randint(52 * 60, 75 * 60)
            print("Pausa de almoço de " + str(int(t_s / 60)) + ' minutos')
            time.sleep(t_s)
            break
        elif datetime.datetime.strptime("12:30:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("19:50:00", "%X").time():
            break
        else:
            # Pausa aleatória entre 10 e 20 minutos
            time.sleep(random.randint(8 * 60, 15 * 60))
    return limite_banheiro_f


# A9017403605 s
if __name__ == '__main__':
    options = webdriver.ChromeOptions()
    path_user = str(pathlib.Path.home()) + r"\AppData\Local\Google\Chrome\User Data\Profile 5"
    options.add_argument("--user-data-dir="+path_user)
    #driver = webdriver.Chrome(chrome_options=options)
    driver = webdriver.Chrome(options=options)
    iniciar()
    i = 1
    #limite_banheiro = random.randint(2, 3)
    #limite_banheiro = pausas_aleatorias_e_horario_comercial(i, limite_banheiro)
    #print("Limite banheiro é de " + str(limite_banheiro) + ' consultas')
    with open(nome_csv_codigos, "r", encoding="utf-8") as lb:
        reader = csv.reader(lb)
        print('Inicio em ' + str(datetime.datetime.now()))
        #iniciar()
        for str_chassi in reader:
            if i >= 1:
                #limite_banheiro = pausas_aleatorias_e_horario_comercial(i, limite_banheiro)
                done = False
                tentativa = 0
                while done == False:
                    tentativa += 1
                    print('Realizando i: ' + str(i) +' / Tent.: ' + str(tentativa) + ' / chassi: ' + str(str_chassi[0]) + ' - ' + str(datetime.datetime.now()))
                    try:
                        del driver.requests
                        #time.sleep(random.randint(2, 12))
                        done = pegar_codigos_aplicados_ao_chassi(str_chassi, i)
                        del driver.requests
                        # Voltará para página inicial - página de pesquisa
                        try:
                            driver.find_element('xpath', '/html/body/app-root/div/app-nav-sidebar/app-sidebar/div/div[2]/app-sidebar-button[1]/div').click()
                        except:
                            time.sleep(random.randint(1, 4))
                            driver.get('https://portal.example.invalid/xhpi/')
                            pass
                    except Exception as e:
                        exc_type, exc_obj, exc_tb = sys.exc_info()
                        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]))
                        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
                    if tentativa >= 4:
                        done = True
            i += 1
    driver.close()
