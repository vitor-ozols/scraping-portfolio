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
delay = 5
driver = webdriver.Chrome()
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
nome_csv_chassi = 'Lista_chassi_since_2017.csv'
nome_csv_codigos = 'Curva_ABC_Limpo.csv'
nome_arquivo_resultado = 'Curva_ABC_Limpo.txt'
xpaths = {
    'xpath_fechar_busca': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/button',
    'xpath_campo_chassi': '//*[@id="identtext"]',
    'xpath_campo_codigo': '//*[@id="partnumber"]',
    'xpath_botao_pesquisar': '/html/body/app-root/app-ident-input/div/div/form/div/div[3]/button',
    'xpath_resultado': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/span'}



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
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: erro página pesquisa, tentará re-logar (iniciar) ' + str(datetime.datetime.now()))
            # No caso de erro -> forçar a ida a página de pesquisa
            iniciar()
            pass



def consulta_codigo_x_chassi(str_chassi, str_codigo):
    try:
        # Aguarda até 5 segundos para o campo de chassi abrir
        temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))
        driver.find_element('xpath', xpaths['xpath_campo_chassi']).clear()
        time.sleep(0.3)
        driver.find_element('xpath', xpaths['xpath_campo_chassi']).send_keys(str_chassi[0])
        time.sleep(0.3)
        # temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_codigo'])))
        driver.find_element('xpath', xpaths['xpath_campo_codigo']).clear()
        time.sleep(0.3)
        driver.find_element('xpath', xpaths['xpath_campo_codigo']).send_keys(str_codigo[0])
        time.sleep(0.3)
        # temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_botao_pesquisar'])))
        driver.find_element('xpath', xpaths['xpath_botao_pesquisar']).click()
        time.sleep(0.3)

        # Aguarda até 5 segundos para caixa de resultado abrir
        temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_resultado'])))

        data = {'Chassi_pesquisado': str_chassi[0],
                'Codigo_pesquisado': str_codigo[0],
                'Resultado': driver.find_element('xpath', xpaths['xpath_resultado']).text}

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
        done = True

        # Tentará fechar a caixa de pesquisa
        try:
            driver.find_element('xpath', xpaths['xpath_fechar_busca']).click()
        except:
            pass
        return True
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]) + ' / código: ' + str(str_codigo[0]) + ' - Tentará ir para forced_go_pg_search e re-iniciará a pesquisa')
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
                counter_codigo = 1
                with open(nome_csv_codigos, "r", encoding="utf-8") as lb_2:
                    # with open('csv_teste.csv', "r", encoding="utf-8") as lb:
                    reader_2 = csv.reader(lb_2)
                    for str_codigo in reader_2:
                        if counter_codigo >= 1:
                            done = False
                            tentativa = 0
                            while done == False:
                                tentativa += 1
                                print('Realizando chassi: ' + str(counter_chassi) +' / código: ' + str(counter_codigo) + ' / Tentativa: ' + str(tentativa) + ' / chassi: ' + str(str_chassi[0]) +' / código: ' + str(str_codigo[0]) + ' - ' + str(datetime.datetime.now()))
                                try:
                                    done = consulta_codigo_x_chassi(str_chassi, str_codigo)
                                except Exception as e:
                                    exc_type, exc_obj, exc_tb = sys.exc_info()
                                    fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                                    print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_chassi[0]) +' / código: ' + str(str_codigo[0]))
                                    print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))

                                if tentativa >= 4:
                                    done = True

                        counter_codigo += 1
            counter_chassi += 1
    driver.close()
