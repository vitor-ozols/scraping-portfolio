from bs4 import BeautifulSoup
from selenium import webdriver
import time
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get('https://www.diferpan.com.br/produtos')
driver.maximize_window()
time.sleep(2)

page = driver.page_source

for r in page:
    for rr in range(1, 2500):            #Linha

        name = ''
        cod = ''
        cod2 = ''
        ean = ''
        ncm = ''
        feat = ''

        for rrr in range(0, 5):         #coluna
            try:
                xpath = '//*[@id="__next"]/div/main/div[1]/div[6]/div/div/div/div['+ str(rr)+ ']/div['+ str(rrr) + ']/div/div[4]/button'
                try:
                    driver.find_element('xpath', xpath.replace(str(rrr), "1"))
                except:
                    pass
                try:
                    driver.find_element('xpath', xpath).click()
                except:
                    pass
                time.sleep(1)
                #clica na ficha técnica
                try:
                    driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/ul/li[2]/span').click()
                    time.sleep(2)
                except:
                    driver.find_element('xpath', '/html/body').send_keys(Keys.PAGE_DOWN)
                    time.sleep(3)
                    driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/ul/li[2]/span').click()
                    time.sleep(2)
                    pass
                try:
                    name = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/h1').text
                except:
                    pass
                try:
                    feat = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/div/div[1]/ul/li[4]').text
                except:
                    pass
                try:
                    cod = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/div/div[1]/table/tbody/tr[1]/td[2]').text
                except:
                    pass
                try:
                    ean = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/div/div[1]/table/tbody/tr[2]/td[2]').text
                except:
                    pass
                try:
                    ncm = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/div[1]/div/div[1]/table/tbody/tr[3]/td[2]').text
                except:
                    pass
                try:
                    cod2 = driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/div/ul/li[1]/strong').text
                except:
                    pass
                driver.find_element('xpath', '//*[@id="__next"]/div/main/div[1]/div[4]/div[1]/div/div/button').click() # Fecha janela

                #print("linha " + str(rr) + " - Coluna " + str(rrr))
                print("linha " + str(rr) + " e Coluna " + str(rrr) + " " + cod.replace("\n","").replace('\r', "") + '\t' + name.replace("\n","").replace('\r', "") + '\t' + feat.replace("\n","<br>").replace('\r', "<br>") + '\t' + ean.replace("\n","").replace('\r', "") + '\t' + ncm.replace("\n","").replace('\r', "") + '\t' + cod2.replace("\n","").replace('\r', "") + '\n')

            except:
                pass


            with open('sdaczxcxz.txt', 'a', encoding='utf-8') as txt:
                txt.write(cod.replace("\n","").replace('\r', "") + '\t' + name.replace("\n","").replace('\r', "") + '\t' + feat.replace("\n","").replace('\r', "") + '\t' + ean.replace("\n","").replace('\r', "") + '\t' + ncm.replace("\n","").replace('\r', "") + '\t' + cod2.replace("\n","").replace('\r', "") + '\n')
                txt.close()
