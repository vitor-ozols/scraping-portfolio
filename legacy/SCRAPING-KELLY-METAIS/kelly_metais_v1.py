from bs4 import BeautifulSoup
import requests
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
link = 'http://www.kellymetais.com.br/resultado-busca'
driver.get(link)

name = ""
linha = ""
carac = ""
img1 = ""
img2 = ""
img3 = ""

i = 17
time.sleep(60)
for pg in range(18,9999):
    i = i + 1

    for r in range(1,13):

        url = driver.find_element('xpath', '//*[@id="produtos"]/div[1]/div[' + str(r) + ']/a').get_attribute('href')
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        driver.get(url)

        try:
            name = str(driver.find_element('xpath', '//*[@id="produtos"]/div[1]/div/h3').text).replace('\n'," | ").replace('\t',"")
        except:
            name = ""
            pass

        try:
            linha = str(driver.find_element('xpath', '//*[@id="produtos"]/div[1]/div/p[1]').text).replace('\n'," ").replace('\t',"")
        except:
            linha = ""
            pass

        try:
            carac = str(driver.find_element('xpath', '//*[@id="produtos"]/div[1]/div/ul').text).replace("\n"," | ").replace('\t',"")
        except:
            carac = ""
            pass

        try:
            img1 = str(driver.find_element('xpath', '//*[@id="produtos"]/div[2]/div/div/div/div[1]/a').get_attribute('href')).replace('\t',"").replace('\n',"").replace('\r',"")
        except:
            ima1 = ""
            pass

        try:
            img2 = str(driver.find_element('xpath', '//*[@id="produtos"]/div[2]/div/div/div/div[2]/a').get_attribute('href')).replace('\t',"").replace('\n',"").replace('\r',"")
        except:
            img2 = ""
            pass

        try:
            img3 = str(driver.find_element('xpath', '//*[@id="produtos"]/div[2]/div/div/div/div[3]/a').get_attribute('href')).replace('\t',"").replace('\n',"").replace('\r',"")
        except:
            img3 = ""
            pass

        driver.close()
        driver.switch_to.window(driver.window_handles[0])

        with open('kellly_selenium_v2.txt', 'a', encoding='utf-8') as txt:
            txt.write(name + '\t' + linha + '\t' + carac + '\t' + img1 + '\t' + img2 + '\t' + img3 + '\t' + url + '\n')
            txt.close()

    print('RASPAGEM DA PÁGINA ' + str(i) + " de 40")

    try:
        driver.find_element('xpath', '//*[@id="produtos"]/div[2]/ul/li[42]/a').click()
        time.sleep(10)
    except:
        break
