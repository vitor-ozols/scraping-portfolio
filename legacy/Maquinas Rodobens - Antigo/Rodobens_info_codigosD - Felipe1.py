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


# Baixar o chrome selenium da versão do Google Crome do seu PC
delay = 10
driver = webdriver.Chrome()
nome_csv = 'Check-ChassiCodD - Felipe1.csv'
nome_txt_resultado = 'Resultado-Check-ChassiCodD - Felipe1.txt'
xpaths = {
    'xpath_fechar_busca': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/button',
    'xpath_campo_chassi': '//*[@id="identtext"]',
    'xpath_campo_codigo': '//*[@id="partnumber"]',
    'xpath_botao_pesquisar': '/html/body/app-root/app-ident-input/div/div/form/div/div[3]/button',
    'xpath_resultado': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/span',
    'xpath_tr': '/html/body/app-root/app-data-card-view/div/div[2]/div/div/app-aggregate-tab/div/table/tbody/tr',
    'xpath_erro_404': '/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div[1]/p',
    'xpath_ficha_dados': '/html/body/app-root/app-data-card-view/div/div[2]/ul/li[1]/a'}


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
                driver.find_element('xpath', '/html/body/div[1]/main/div/div[1]/div/div/div[1]/form/div[2]/div[1]/button').click()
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
    done_f = False
    tentativa_pg = 0
    while done_f == False:
        tentativa_pg += 1

        # Tenta abrir a página de pesquisa
        try:
            driver.get('https://portal.example.invalid/xhpi/')
            time.sleep(4*tentativa_pg)
            temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))
            done_f = True
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: erro página pesquisa, tentará re-logar (iniciar) ' + str(datetime.datetime.now()))
            # No caso de erro -> forçar a ida a página de pesquisa
            iniciar()
            pass



def wait_loading_tables ():
    xpath_w = '/html/body/div[1]/div/div/div[2]/div/div/section/div[2]/form/div/div/div[1]/div[2]/div[3]'
    done_w = False
    counter_w = 0
    while done_w == False:
        try:
            temp_w = driver.find_element('xpath', xpath_w)
            style = temp_w.get_attribute('style')
            if 'block' in style:
                time.sleep(0.3)
            else:
                done_w = True
        except:
            pass
        counter_w += 1
        if counter_w >= 50:
            done_w = True


def wait_loading_xhpi():
    xpath_w_xhpi = '/html/body/div[2]'
    done_w = False
    counter_w = 0
    while done_w == False:
        try:
            temp_w = driver.find_element('xpath', xpath_w_xhpi)
            att = temp_w.get_attribute('class')
            if 'd-print-none hide' in att:
                time.sleep(0.3)
            else:
                done_w = True
        except:
            pass
        counter_w += 1
        if counter_w >= 50:
            done_w = True


def agregados(r):
    try:
        driver.get('https://portal.example.invalid/xhpi/datacard/chassis/' + str(r[0]) + '/agg?lang=pt')
        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_ficha_dados'])))
        time.sleep(0.3)
        wait_loading_xhpi()
        qtd_linhas = len(driver.find_elements('xpath', xpaths['xpath_tr']))
        for numero_linha in range(1, qtd_linhas + 1, 1):
            data = {}
            data['Chassi'] = r[0]
            data['Nome'] = driver.find_element('xpath', xpaths['xpath_tr'] + '[' + str(numero_linha) + ']/td[1]').text
            data['Número do agregado'] = driver.find_element('xpath', xpaths['xpath_tr'] + '[' + str(numero_linha) + ']/td[2]').text

            if not (os.path.isfile(nome_txt_resultado)):
                colunas = list(data.keys())
                with open(nome_txt_resultado, 'a', encoding='utf-8') as txt:
                    text_write = (str('\t'.join(colunas)))
                    txt.write(text_write + '\n')
                    txt.close()
                del colunas
            colunas = list(data.values())
            with open(nome_txt_resultado, 'a', encoding='utf-8') as txt:
                txt.write(str('\t'.join(colunas)) + '\n')
                txt.close()
            del colunas


        try:
            if 'Status: 404' in driver.find_element('xpath', xpaths['xpath_erro_404']).text:
                data = {}
                data['Chassi'] = r[0]
                data['Nome'] = 'Erro 404'
                data['Número do agregado'] = ''

                if not (os.path.isfile(nome_txt_resultado)):
                    colunas = list(data.keys())
                    with open(nome_txt_resultado, 'a', encoding='utf-8') as txt:
                        text_write = (str('\t'.join(colunas)))
                        txt.write(text_write + '\n')
                        txt.close()
                    del colunas
                colunas = list(data.values())
                with open(nome_txt_resultado, 'a', encoding='utf-8') as txt:
                    txt.write(str('\t'.join(colunas)) + '\n')
                    txt.close()
                del colunas
        except:
            pass

        return True
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(r[0]) + ' - Tentará ir para forced_go_pg_search e re-iniciará a pesquisa')
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
        forced_go_pg_search()
        return False



if __name__ == '__main__':
    i = 0
    print('Inicio em ' + str(datetime.datetime.now()))
    iniciar()
    with open(nome_csv, "r", encoding="utf-8") as lb:
    #with open('csv_teste.csv', "r", encoding="utf-8") as lb:
        reader = csv.reader(lb)
        for r in reader:
            done = False
            # i += 1
            if i >= 0:
                tentativa = 0
                while done == False:
                    tentativa += 1
                    print('Realizando código: ' + str(r[0]) +' / i: ' + str(i) + ' / Tentativa: ' + str(tentativa) + ' - ' + str(datetime.datetime.now()))

                    done = agregados(r)

                    if tentativa >= 3:
                        done = True
                        with open('errors.txt', 'a', encoding='utf-8') as txt2:
                            txt2.write('Erro na execução' + '\t' + r[0] + '\n')
                            txt2.close()
            i += 1

    driver.close()
