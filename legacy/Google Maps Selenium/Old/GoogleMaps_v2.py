from os import environ as _legacy_environ
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import time, urllib


# link 1 = https://www.google.com/maps/search/
# link 2 = https://www.google.com/search?tbm=lcl&q=
# pagination = &start=20 (pagina 2) &start=20 (pagina 4)

def Raspagem(r, rr):
    n1 = ""
    c1 = ""
    lc1 = ""

    try:
        time.sleep(5)

        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//a[@role="link"]')))

        n1 = driver.find_elements('xpath', '//div[@aria-level="3"]')
        c1 = driver.find_elements('xpath', '//span[@class="rllt__details lqhpac"]')
        # c1 = driver.find_elements_by_xpath('//span[@class="rllt__details lqhpac"]/div')
        # d1 = driver.find_elements_by_xpath('//span[@class="rllt__details lqhpac"]/div[2]')
        lc1 = driver.find_elements('xpath', '//a[@style="cursor:pointer"]')
        Celulares = ""

        for n, c, lc in zip(n1, c1, lc1):

            url = r.replace('https://www.google.com/search?tbm=lcl&q=', "").replace("+", " ")
            loc = lc.get_attribute('data-url')
            name = str(n.text).replace("\n", " - ")
            cat = str(c.text).replace("\n", " - ")
            # det = str(d.text).replace("\n", " - ")

            a = urllib.parse.unquote(loc).replace('/maps/dir//', "").replace('+', " ")
            b = a[0:a.find('/data')]

            # t_ = det.replace(') ', ')')
            t__ = name.replace(') ', ')')
            t___ = cat.replace(') ', ')')

            try:
                t = t__.split() + t___.split()  # + t_.split()
            except:
                t = list()

            t1 = ""
            cel = ""
            telf = ""

            for telf in t:

                if "(" in telf and ")" in telf and "-" in telf:
                    t1 = telf + " | " + t1

                if "(" in telf and ")" in telf and "-" in telf and len(telf) == 14:
                    cel = telf + " | " + cel

            escrever = r + '\t' + rr + '\t' + b + "\t" + name + "\t" + cat + '\t' + t1 + "\t" + cel

            with open('google_maps_v3_final.txt', 'a', encoding="utf-8") as note:
                note.write(escrever + "\n")
                note.close()
            print(r + '\t' + rr + '\t' + b + "\t" + name + "\t" + cat + '\t' + t1 + "\t" + cel)
            Celulares = str(cel.replace(" | ", " ") + " " + Celulares)

    except:
        escrever = "Sem mais resultados para " + r.replace('https://www.google.com/search?tbm=lcl&q=', "").replace("+",
                                                                                                                   " ")
        with open('google_maps_v3_final.txt', 'a', encoding="utf-8") as note:
            note.write(escrever + "\n")
            note.close()
        num = "sem número nessa bagaça então vamos fingir que é uma lista gigante com dez espaços"
        return num
    return Celulares


if __name__ == "__main__":
    chrome_options = webdriver.ChromeOptions()
    # chrome_options.add_argument('--headless')
    # chrome_options.add_argument('--no-sandbox')
    # chrome_options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=chrome_options)
    try:

        # Lista de busca com os termos especificados;

        data = r'C:\Users\example-user\PycharmProjects\pythonProject\Google Maps\data.txt'

        """
        r = open(data, 'r', encoding="utf8").read().split('\n')
        a = [f"https://www.google.com/search?tbm=lcl&q=Auto+Elétrica+{str(i).replace(' ', '+')}" for i in r]
        o = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Mecânica+{str(i).replace(' ', '+')}" for i in r]
        f = [f"https://www.google.com/search?tbm=lcl&q=Funilaria+{str(i).replace(' ', '+')}" for i in r]
        c = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Caminhão+{str(i).replace(' ', '+')}" for i in r]
        d = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Diesel+{str(i).replace(' ', '+')}" for i in r]

        start_urls = a + o + f + c + d
        """
        r = open(data, 'r', encoding="utf8").read().split('\n')
        start_cidades = [i for i in r]
        start_textos = ['Auto Elétrica', 'Oficina Mecânica',
                        'Funilaria']  # , 'Oficina Caminhão', 'Oficina Diesel']  # 'Auto Elétrica', 'Oficina Mecânica', 'Funilaria',

        q = 0
        driver.get('https://www.google.com.br/')
        xpath = '/html/body/div[1]/div[3]/form/div[1]/div[1]/div[1]/div/div[2]/input'
        driver.find_element('xpath', xpath).send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
        driver.find_element('xpath', xpath).send_keys(Keys.ENTER)
        time.sleep(3)
        for r in driver.find_elements('tag name', 'a'):
            try:
                if 'tbm=lcl' in r.get_attribute('href'):
                    r.click()
                    break
            except:
                pass
        xpath_input = '/html/body/div[3]/form/div[1]/div[2]/div/div[1]/div[1]/div/div/div[2]/div/input[1]'
        for r in start_textos:
            for rr in start_cidades:
                q = q + 1

                if q >= 16710:

                    Celulares = ""
                    # driver.get(r)
                    driver.find_element('xpath', xpath_input).clear()
                    time.sleep(0.5)
                    driver.find_element('xpath', xpath_input).send_keys(r, ' ', rr)
                    time.sleep(0.5)
                    driver.find_element('xpath', xpath_input).send_keys(Keys.ENTER)
                    time.sleep(5)

                    temp = Raspagem(r, rr)
                    #                    try:
                    num = (len(temp.split()))
                    #                    except:
                    #                        num = 10

                    """
                    try:
                        num = (len(Raspagem().split()))
                    except:
                        # Quando o google bloqueia o IP :
                        driver.close()
                        time.sleep(30)
                        PROXY = "192.0.2.1:3128"
                        chrome_options = Options()
                        #chrome_options.add_argument('--headless')
                        #chrome_options.add_argument('--no-sandbox')
                        #chrome_options.add_argument('--disable-dev-shm-usage')
                        chrome_options.add_argument('--proxy-server=http://%s' % PROXY)
                        #Login IP Novo
                        driver = webdriver.Chrome('chromedriver', chrome_options=chrome_options)
                        driver.get(r)
                        time.sleep(30)
                        driver.close()
                        #chrome_options.add_argument('--headless')
                        #chrome_options.add_argument('--no-sandbox')
                        #chrome_options.add_argument('--disable-dev-shm-usage')
                        # Login IP Antigo
                        driver = webdriver.Chrome('chromedriver', chrome_options=chrome_options)
                        driver.get(r)
                        time.sleep(5)
                        Raspagem()
                        try:
                            num = (len(Raspagem().split()))
                        except:
                            num = 10
                    """
                    print(str(q) + " | Telefones: " + str(num))

                    # Condições para Paginação, se não encontrar 10 celulares muda de página, se acabar a paginação, ele considerar 10 e quebra o while

                    var = 0
                    calc = 0
                    pagina = 1
                    while num <= 10:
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
                                    # try:
                                    num = num + (len(temp.split()))
                                    '''except:
                                        num = 11
                                        pass
                                    break'''
                            except:
                                pass
                        if achou_prox_pg == False:
                            num = 11
                        print(str(q) + " | Telefones: " + str(num))
    except Exception as e:
        print(e)
        driver.close()
        print('Fudeu')
