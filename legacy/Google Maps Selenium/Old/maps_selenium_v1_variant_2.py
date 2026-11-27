from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import time

#link 1 = https://www.google.com/maps/search/
#link 2 = https://www.google.com/search?tbm=lcl&q=
#pagination = &start=20 (pagina 2) &start=20 (pagina 4)

def Raspagem():

    try:
        time.sleep(1.5)

        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//a[@role="link"]')))

        n1 = driver.find_elements('xpath', '//div[@aria-level="3"]')
        c1 = driver.find_elements('xpath', '//span[@class="rllt__details lqhpac"]/div')
        d1 = driver.find_elements('xpath', '//span[@class="rllt__details lqhpac"]/div[2]')
        Celulares = ""

        for n,c,d in zip(n1, c1, d1):

            url = r.replace('https://www.google.com/search?tbm=lcl&q=',"").replace("+"," ")
            name = str(n.text).replace("\n"," - ")
            cat = str(c.text).replace("\n"," - ")
            det = str(d.text).replace("\n"," - ")

            t_ = det.replace(') ',')')
            t__ = name.replace(') ',')')
            t___ = cat.replace(') ',')')
            t = t_.split() + t__.split() + t___.split()

            t1 = ""
            cel = ""

            for telf in t:

                if "(" in telf and ")" in telf and "-" in telf:

                    t1 = telf + " | " + t1

                if "(" in telf and ")" in telf and "-" in telf and len(telf) == 14:

                    cel = telf + " | " + cel

            escrever = url + "\t" + name + "\t" + cat + "\t" + det + '\t' + t1 + "\t" + cel

            with open('google_maps_v1.txt', 'a', encoding="utf-8") as note:
                note.write(escrever + "\n")
                note.close()

            print(url + "\t" + name + "\t" + cat + "\t" + det + '\t' + t1 + "\t" + cel)

            Celulares = str(cel.replace(" | "," ") + " " + Celulares)

    except:

        escrever = "Sem mais resultados para " + r.replace('https://www.google.com/search?tbm=lcl&q=',"").replace("+"," ")

        with open('google_maps_v1.txt', 'a', encoding="utf-8") as note:
            note.write(escrever + "\n")
            note.close()

        num = 100
        return num
    return Celulares

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
driver = webdriver.Chrome(options=chrome_options)


data = r'C:\Users\example-user\PycharmProjects\pythonProject\Google Maps\data.txt'
r = open(data, 'r', encoding="utf8").read().split('\n')

a = [f"https://www.google.com/search?tbm=lcl&q=Auto+Elétrica+{str(i).replace(' ', '+')}" for i in r]
o = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Mecânica+{str(i).replace(' ', '+')}" for i in r]
f = [f"https://www.google.com/search?tbm=lcl&q=Funilaria+{str(i).replace(' ', '+')}" for i in r]
#c = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Caminhão+{str(i).replace(' ', '+')}" for i in r]
#d = [f"https://www.google.com/search?tbm=lcl&q=Oficina+Diesel+{str(i).replace(' ', '+')}" for i in r]

start_urls = a + o + f #+ c + d

q = 0

for r in start_urls:

    q = q + 1

    if q >= 593:

        Celulares = ""

        driver.get(r)
        Raspagem()
        try:
            num = (len(Raspagem().split()))
        except:
            driver.close()
            time.sleep(60)
            PROXY = "192.0.2.1:3128"
            P_LISTA = ["192.0.2.1:3128", "192.0.2.1:3128", "192.0.2.1:80","192.0.2.1:8080", "192.0.2.1:8080"]
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--proxy-server=http://%s' % PROXY)
            driver = webdriver.Chrome(options=chrome_options)
            driver.get(r)
            time.sleep(30)
            driver.close()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            driver = webdriver.Chrome(options=chrome_options)
            driver.get(r)
            time.sleep(2)
            Raspagem()
            num = (len(Raspagem().split()))

        var = 0
        calc = 0

        print(str(q) + " | Telefones: " + str(num))

        while num <= 10:
            var = var + 20
            calc = calc + 1
            driver.get(r + "&start=" + str(var))
            Raspagem()
            try:
                num = num + (len(Raspagem().split()))
            except:
                num = 11
                pass
            print(str(q) + " | Telefones: " + str(num))

    #input()
