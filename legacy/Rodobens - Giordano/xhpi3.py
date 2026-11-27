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


delay = 25
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
nome_csv_codigos = 'chassi.csv'
nome_arquivo_resultado = 'resultado-maisvendidos2010a2020-26-08-2021.txt'
nome_arquivo_json = 'json-maisvendidos2010a2020-26-08-2021.txt'
nome_arquivo_evolucao = 'evolucao-maisvendidos2010a2020-26-08-2021.txt'
nome_arquivo_n1_nao_feito = 'n1_nao_feito_26-08-2021.txt'
nome_todas_n1 = 'todas_n1.txt'
pasta_arq_img_sem_bolinha = r'Sem Bolinha' + '\\'

### Funções Básicas (esperar elementos)  -------------------------------------

def wait(xpath):
    c = 0
    while True:
        c = c + 1
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            break
        except:
            pass
        if c > 10:
            raise Exception('Erro em esperar, 10 tentativas realizadas')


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


def acept_cookies():
    c = 1
    while True:
        c = c + 1
        time.sleep(1)
        try:
            print('Aceitar cookies - tentativa xpath 1')
            driver.find_element(By.XPATH, '/html/body/div[2]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
            time.sleep(2 * multiplicador_time)
            break
        except:
            pass
        try:
            print('Aceitar cookies - tentativa xpath 2')
            driver.find_element(By.XPATH, '/html/body/div[3]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
            time.sleep(2 * multiplicador_time)
            break
        except:
            pass
        try:
            print('Aceitar cookies - tentativa xpath 3')
            driver.find_element(By.XPATH, '//button[@id="uc-btn-accept-banner"]').click()
            time.sleep(2 * multiplicador_time)
            break
        except:
            pass
        try:
            print('Aceitar cookies - tentativa xpath 4')
            driver.find_element(By.XPATH, '//button[@id="c-p-bn"]').click()
            time.sleep(2 * multiplicador_time)
            break
        except:
            pass
        if c >= 10:
            print('Botão de Coookies não encontrado!')
            break

### Funções de Operação (iniciar, logar, operar) -------------------

def login():

    acess_button_xpath = '//button[contains(.,"Acessar")]'
    user_xpath = '//*[@id="userid"]'
    continue_button_xpath = '//button[@id="next-btn"]'
    password_xpath = '//input[@id="password"]'
    submit_button_xpath = '//button[@id="loginSubmitButton"]'
    xentry_parts_xpath = '//*[@class="name"]//*[contains(.,"XENTRY Parts Information")]'
    user = _legacy_environ['LEGACY_USER']
    password = _legacy_environ['LEGACY_PASSWORD']

    try:
        print('Tentando Realizar Login - Método sem usuário preenchido')
        driver.find_element(By.XPATH, acess_button_xpath).click()
        time.sleep(5)
        wait(user_xpath)
        acept_cookies()
        time.sleep(2)
        driver.find_element(By.XPATH, user_xpath).send_keys(user)
        time.sleep(2)
        driver.find_element(By.XPATH, continue_button_xpath).click()
        time.sleep(2)
        driver.find_element(By.XPATH, password_xpath).send_keys(password)
        time.sleep(2)
        driver.find_element(By.XPATH, submit_button_xpath).click()
    except:
        pass
    try:
        print('Tentando Realizar Login - Usuário preenchido')
        time.sleep(2)
        driver.find_element(By.XPATH, password_xpath).send_keys(password)
        time.sleep(2)
        driver.find_element(By.XPATH, submit_button_xpath).click()
    except:
        pass

    acept_cookies()
    time.sleep(2)
    driver.find_element(By.XPATH, xentry_parts_xpath).click()
    time.sleep(10)
    coisa = 0

def iniciar():

    driver.get('https://www.google.com.br/')
    driver.maximize_window()
    time.sleep(4)
    driver.get('https://portal.example.invalid/home/')
    time.sleep(5)
    acept_cookies()
    time.sleep(5)
    login()

### Fim operação básica

if __name__ == '__main__':

    options = webdriver.ChromeOptions()
    path = open('chromepath.txt', encoding='utf-8').read()
    options.add_argument(path)
    #options.add_argument(r'--profile-directory=Default')
    driver = webdriver.Chrome(options=options)
    iniciar()

    with open(nome_csv_codigos, "r", encoding="utf-8") as lb:
        reader = csv.reader(lb)
        print('Inicio em ' + str(datetime.datetime.now()))
        #iniciar()
        n = int(open('contador.txt', 'r', encoding="utf8").read())
        for str_chassi in reader:
            i += 1
            if i >= n:
                open('contador.txt', 'w', encoding="utf8").write(str(i))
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
