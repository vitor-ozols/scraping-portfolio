from os import environ as _legacy_environ
from bs4 import BeautifulSoup
from selenium import webdriver
import time, re, csv, os, sys, datetime
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import requests
from pathlib import Path
import urllib.request


# Baixar o chrome selenium da versão do Google Crome do seu PC
delay = 20
driver = webdriver.Chrome()
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
nome_csv_chassi = 'Lista_chassi_since_2017.csv'
nome_csv_codigos = 'Curva_ABC_Limpo.csv'
nome_arquivo_resultado = 'lista_codigos_chassi.txt'
xpaths = {
    'xpath_fechar_busca': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/button',
    'xpath_campo_chassi': '//*[@id="identtext"]',
    'xpath_campo_codigo': '//*[@id="partnumber"]',
    'xpath_botao_pesquisar': '/html/body/app-root/app-ident-input/div/div/form/div/div[3]/button',
    'xpath_resultado': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/span',
    'xpath_chassi_nao_localizado': '/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div[1]/p',
    'xpath_sessao_expirada': '/html/body/ngb-modal-window/div/div/app-confirm-dialog/div[2]/button',
    'xpath_todas_categorias_1': '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li',
    'xpath_todas_categorias_2': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[1]/app-kg-selection/div/ul[2]/li',
    'xpath_todas_categorias_3_1': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[2]/div[2]/div/app-tuselection/div/div[2]/ul/li',
    'xpath_todas_categorias_3_2': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[2]/div[2]/div/app-tuselection/div/div[2]/ul/li/ul/li',
    'xpath_image': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[3]/app-image-panel/div/div[1]/div[1]/div/div[1]/img',
    'xpath_fechar_cookies': '/html/body/div[1]/div[6]/div/div/div[3]'
}




def iniciar():
    done_i = False
    multiplicador_time = 1
    while done_i == False:
        try:
            driver.get('https://www.google.com.br/')
            time.sleep(1*multiplicador_time)
            driver.maximize_window()
            # driver.get('chrome://settings/')
            # driver.execute_script('chrome.settingsPrivate.setDefaultZoom(0.67);')
            # time.sleep(2*multiplicador_time)
            driver.get('https://portal.example.invalid/home/')
            time.sleep(1*multiplicador_time)
            try:
                driver.find_element('xpath', '/html/body/div/div[1]/button').click()
                time.sleep(1*multiplicador_time)
            except:
                driver.get('https://portal.example.invalid/wps/myportal/functions/tlv')
                time.sleep(1 * multiplicador_time)
                pass

            try:
                driver.find_element('xpath', '//*[@id="userid"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
                driver.find_element('xpath', '//*[@id="next-btn"]').click()
                time.sleep(1*multiplicador_time)
            except:
                pass

            try:
                # Legacy configuration removed.
                driver.find_element('xpath',
                    '/html/body/div[1]/main/div/div[1]/div/div/div[1]/form/div[2]/div[1]/div/input').send_keys(
                    _legacy_environ['LEGACY_BROWSER_INPUT_2'])
                time.sleep(1 * multiplicador_time)
            except:
                pass

            try:
                # driver.find_element_by_xpath('//*[@id="loginSubmitButton"]').click()
                driver.find_element('xpath',
                    '/html/body/div[1]/main/div/div[1]/div/div/div[1]/form/div[2]/div[1]/button').click()
                time.sleep(2 * multiplicador_time)
            except:
                pass

            try:
                # Tentará abrir página do buscado -> novo método
                driver.get('https://portal.example.invalid/xhpi/')
                time.sleep(4*multiplicador_time)
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/div/app-tiles/div[2]/div[1]/app-tile').click()
            except:
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/app-tiles/div[2]/div[1]/app-tile').click()
                pass

            try:
                driver.find_element('xpath', xpaths['xpath_fechar_cookies']).click()
            except:
                pass

            temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))

            done_i = True
        except Exception as e:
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
            temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))
            done_i = True
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: erro página pesquisa, tentará re-logar (iniciar) ' + str(datetime.datetime.now()))
            # No caso de erro -> forçar a ida a página de pesquisa
            iniciar()
            pass



def consulta_codigos_de_chassi(str_chassi):
    try:
        driver.get('https://portal.example.invalid/xhpi/navigate;bm=' + str_chassi[0])
        time.sleep(3)

        # Tenta analisar se o chassi está errado
        try:
            if 'O número de identificação inserido não é válido.' in driver.find_element('xpath', xpaths['xpath_chassi_nao_localizado']).text:
                return True
        except:
            pass
        xpath = xpaths['xpath_todas_categorias_1']
        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
        qtd_categoria_1 = len(driver.find_elements('xpath', xpath))
        for i_categoria_1 in range(qtd_categoria_1):
            xpath = xpaths['xpath_todas_categorias_1'] + '[' + str(i_categoria_1 + 1) + ']'
            temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
            categoria_1 = driver.find_element('xpath', xpath)
            texto_categoria_1 = categoria_1.text
            # Tenta analisar se a categoria não nos interessa
            try:
                if categoria_1.get_attribute('title') == 'Materiais de pintura e operação' or categoria_1.get_attribute('title') == 'Pacotes':
                    continue
            except:
                pass

            link_1 = driver.current_url
            categoria_1.click()
            time.sleep(1)
            xpath = xpaths['xpath_todas_categorias_2']
            try:
                temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
            except:
                continue
            qtd_categoria_2 = len(driver.find_elements('xpath', xpath))
            for i_categoria_2 in range(qtd_categoria_2):
                xpath = xpaths['xpath_todas_categorias_2'] + '[' + str(i_categoria_2 + 1) + ']/div/div[1]/span'
                temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
                categoria_2 = driver.find_element('xpath', xpath)
                texto_categoria_2 = driver.find_element('xpath', xpaths['xpath_todas_categorias_2'] + '[' + str(i_categoria_2 + 1) + ']').text.replace('\n', ' ')
                scroll = (i_categoria_2 + 1)*30
                driver.execute_script('document.querySelector("body > app-root > app-inquiry-main > div.scroll-container.d-print-none").scrollTop=' + str(scroll))
                link_2 = driver.current_url
                categoria_2.click()
                time.sleep(1)
                try:
                    temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_todas_categorias_3_1'])))
                except:
                    continue
                qtd_categoria_3_1 = len(driver.find_elements('xpath', xpaths['xpath_todas_categorias_3_1']))
                for i_categoria_3_1 in range(qtd_categoria_3_1):
                    time.sleep(1)
                    xpath = xpaths['xpath_todas_categorias_3_1'] + '[' + str(i_categoria_3_1 + 1) + ']' + '/ul/li'
                    temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
                    texto_categoria_3 = driver.find_element('xpath', xpaths['xpath_todas_categorias_3_1'] + '[' + str(i_categoria_3_1 + 1) + ']').text
                    qtd_categoria_3_2 = len(driver.find_elements('xpath', xpath))
                    for i_categoria_3_2 in range(qtd_categoria_3_2):
                        time.sleep(1)
                        xpath = xpaths['xpath_todas_categorias_3_1'] + '[' + str(i_categoria_3_1 + 1) + ']' + '/ul/li[' + str(i_categoria_3_2 + 1) + ']'
                        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
                        categoria_3 = driver.find_element('xpath', xpath)
                        scroll = int(categoria_3.location['y']) - (265)
                        driver.execute_script('document.querySelector("body > app-root > app-inquiry-main > div.scroll-container.d-print-none").scrollTop=' + str(scroll))
                        #driver.execute_script("arguments[0].scrollIntoView();", categoria_3)
                        link_3 = driver.current_url
                        categoria_3.click()
                        time.sleep(2)

                        print(texto_categoria_1 + ' - ' + texto_categoria_2 + ' - ' + texto_categoria_3 + ' - ' + str(datetime.datetime.now()))
                        xpath = xpaths['xpath_image']
                        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))
                        for item in driver.find_element('css selector', 'div.list-container').find_elements('tag name', 'li'):
                            if item.get_attribute('part-number') is None:
                                continue
                            data = {'Chassi_pesquisado': str_chassi[0],
                                    'Codigo_localizado': item.get_attribute('part-number')}

                            if not (os.path.isfile(nome_arquivo_resultado)):
                                colunas = list(data.keys())
                                with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                                    text_write = (str('\t'.join(colunas)))
                                    txt.write(text_write + '\n')
                                    txt.close()
                                del colunas
                            colunas = list(data.values())
                            with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                                txt.write(str('\t'.join(colunas)) + '\n')
                                txt.close()
                            del colunas
                        if i_categoria_3_1 != (qtd_categoria_3_1 - 1) or i_categoria_3_2 != (qtd_categoria_3_2 - 1):
                            driver.get(link_3)
                if i_categoria_2 != (qtd_categoria_2 - 1):
                    driver.get(link_2)
            driver.get(link_1)

        return True
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]) + ' - Tentará ir para forced_go_pg_search e re-iniciará a pesquisa')
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
        forced_go_pg_search()
        return False



# A9017403605
if __name__ == '__main__':
    print('Inicio em ' + str(datetime.datetime.now()))
    iniciar()
    counter_chassi = 1
    with open(nome_csv_chassi, "r", encoding="utf-8") as lb:
    #with open('csv_teste.csv', "r", encoding="utf-8") as lb:
        reader = csv.reader(lb)
        for str_chassi in reader:
            if counter_chassi >= 1:
                done = False
                tentativa = 0
                while done == False:
                    tentativa += 1
                    print('Realizando chassi: ' + str(counter_chassi) +' / Tentativa: ' + str(tentativa) + ' / chassi: ' + str(str_chassi[0]) + ' - ' + str(datetime.datetime.now()))
                    try:

                        done = consulta_codigos_de_chassi(str_chassi)

                        # Tentará voltar para página de pesquisa
                        #try:
                        #    driver.get('https://portal.example.invalid/xhpi/')
                        #except:
                        #    pass

                    except Exception as e:
                        exc_type, exc_obj, exc_tb = sys.exc_info()
                        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]))
                        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))

                    if tentativa >= 4:
                        done = True

            counter_chassi += 1
    driver.close()
