from os import environ as _legacy_environ
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import time, urllib, os


# link 1 = https://www.google.com/maps/search/
# link 2 = https://www.google.com/search?tbm=lcl&q=
# pagination = &start=20 (pagina 2) &start=20 (pagina 4)

def Raspagem(r, rr):
    n1 = ""
    c1 = ""
    lc1 = ""
    b = ""

    try:
        time.sleep(5)

        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//a[@role="link"]')))

        n1 = driver.find_elements('xpath', '//div[@aria-level="3"]')
        c1 = driver.find_elements('xpath', '//span[@class="rllt__details lqhpac"]')
        # c1 = driver.find_elements_by_xpath('//span[@class="rllt__details lqhpac"]/div')
        # d1 = driver.find_elements_by_xpath('//span[@class="rllt__details lqhpac"]/div[2]')
        lc1 = driver.find_elements('xpath', '//a[@role="link"]')
        Celulares = ""
        b = ""
        for n, c, lc in zip(n1, c1, lc1):

            url = r.replace('https://www.google.com/search?tbm=lcl&q=', "").replace("+", " ")
            loc = lc.get_attribute('data-url')
            name = str(n.text).replace("\n", " - ")
            cat = str(c.text).replace("\n", " - ")

            webdriver.ActionChains(driver).move_to_element(lc).click(lc).perform()
            WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//span[@class="LrzXr"]')))
            time.sleep(2)
            b = driver.find_element('xpath', '//span[@class="LrzXr"]').text
            esc = driver.find_element('xpath', '//*[@id="rhs"]/div/div[2]/div/span')
            webdriver.ActionChains(driver).move_to_element(esc).click(esc).perform()
            time.sleep(1)

            # t_ = det.replace(') ', ')')
            t__ = name.replace(') ', ')')
            t___ = cat.replace(') ', ')')

            try:
                t = t__.split() + t___.split()  # + t_.split()
            except:
                t = ["", ""]

            t1 = ""
            cel = ""

            for telf in t:

                if "(" in telf and ")" in telf and "-" in telf:
                    t1 = telf + " | " + t1

                if "(" in telf and ")" in telf and "-" in telf and len(telf) == 14:
                    cel = telf + " | " + cel

            escrever = r + '\t' + rr + '\t' + b + "\t" + name + "\t" + cat + '\t' + t1 + "\t" + cel

            with open('google_maps_v3_final_p2.txt', 'a', encoding="utf-8") as note:
                note.write(escrever + "\n")
                note.close()
            print(r + '\t' + rr + '\t' + b + "\t" + name + "\t" + cat + '\t' + t1 + "\t" + cel)
            Celulares = str(cel.replace(" | ", " ") + " " + Celulares)

    except:
        escrever = "Sem mais resultados para " + r.replace('https://www.google.com/search?tbm=lcl&q=', "").replace("+"," ")
        with open('google_maps_brasil_p2.txt', 'a', encoding="utf-8") as note:
            note.write(escrever + "\n")
            note.close()
        num = [None]*1000000
        return num
    return Celulares


if __name__ == "__main__":
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--headless')
    driver = webdriver.Chrome(options=chrome_options)
    try:

        # Lista de busca com os termos especificados;

        data = r'C:\Users\example-user\PycharmProjects\pythonProject\Google Maps\data.txt'

        r = open(data, 'r', encoding="utf8").read().split('\n')
        start_cidades = [i for i in r]
        start_textos = [
            'Auto Peças Colheitadeiras'
        ]

        q = 0
        driver.get('https://www.google.com.br/')
        print("entrei no site")
        xpath = '/html/body/div[1]/div[3]/form/div[1]/div[1]/div[1]/div/div[2]/input'
        driver.find_element('xpath', xpath).send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
        driver.find_element('xpath', xpath).send_keys(Keys.ENTER)
        time.sleep(3)
        print('Pesquisei auto elétrica')
        for r in driver.find_elements('tag name', 'a'):
            try:
                if 'tbm=lcl' in r.get_attribute('href'):
                    r.click()
                    print("cliquei no maps")
                    break
            except:
                pass

        xpath_input = '/html/body/div[3]/form/div[1]/div[2]/div/div[1]/div[1]/div/div/div[2]/div/input[1]'
        #xpath_input = '/html/body/div[3]/div[2]/form/div[1]/div[2]/div/div[1]/div[1]/div/div/div[2]/div/input[1]'

        '''x = True
        while x == True:
            try:
                driver.find_element_by_xpath(xpath_input)
                x = False
            except:
                driver.refresh()
                time.sleep(10)
                x = True'''

        i = 0
        n = int(open('contador.txt', 'r', encoding="utf8").read())
        for r in start_textos:
            for rr in start_cidades:
                i = i + 1
                if i >= n:
                    open('contador.txt', 'w', encoding="utf8").write(str(i))

                    Celulares = ""
                    # driver.get(r)
                    driver.find_element('xpath', xpath_input).clear()
                    time.sleep(0.5)
                    driver.find_element('xpath', xpath_input).send_keys(r, ' ', rr)
                    time.sleep(0.5)
                    driver.find_element('xpath', xpath_input).send_keys(Keys.ENTER)
                    time.sleep(5)

                    print("Realizando Buscas")

                    temp = Raspagem(r, rr)
                    try:
                        num = (len(temp.split()))
                    except:
                        num = 1000000

                    print(str(q) + " | Telefones: " + str(num))

                    # Condições para Paginação, se não encontrar 10 celulares muda de página, se acabar a paginação, ele considerar 10 e quebra o while

                    var = 0
                    calc = 0
                    pagina = 1
                    while num <= 1000000:
                        pagina += 1
                        var = var + 20
                        calc = calc + 1
                        achou_prox_pg = False
                        xpath_paginas = '/html/body/div[6]/div/div[8]/div[1]/div/div/div[2]/div[2]/div/div/div/div/div/div/div/div[2]/div/table/tbody/tr/td[*]/a'
                        for r2 in driver.find_elements('xpath', xpath_paginas):
                            try:
                                if str(pagina) == r2.text:
                                    r2.click()
                                    achou_prox_pg = True
                                    time.sleep(3)
                                    temp = Raspagem(r, rr)
                                    try:
                                        num = num + (len(temp.split()))
                                    except:
                                        num = 1000000
                                        pass
                                    break
                            except:
                                pass
                        if achou_prox_pg == False:
                            num = 1000000
                            break
                        print(str(q) + " | Telefones: " + str(num))
    except Exception as e:
        print(e)
        driver.close()
        print('Fudeu - Colheitadeiras')
        time.sleep(60)
        os.system("GoogleMaps_AUTOEPEÇAS2.py 1")
