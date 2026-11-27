from bs4 import BeautifulSoup
import requests
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
link = 'https://loja.vedacit.com.br/categoria/impermeabilizantes'
driver.get(link)


for pg in range(1,20):

    resposta = requests.get(link)
    nav = resposta.content
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    time.sleep(3)

    if pg > 1:
        try:
            driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[2]/button[8]').click()
        except:
            driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[2]/button[7]').click()

        time.sleep(2)

    att = ""
    dim = ""
    desc = ""
    nome = ""
    image = ""
    pdf = ""

    for list in soup.find_all('a', attrs={"class": 'imagelink'}):

        link2 ='https://loja.vedacit.com.br' + list['href']
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        driver.get(link2)
        time.sleep(5)
        try:
            att = str(driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[2]/table[1]/tbody').text).replace('\n', " | ")
        except:
            att = ""
            pass
        try:
            dim = str(driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[2]/table[2]/tbody').text).replace('\n', " | ")
        except:
            pass
        try:
            desc = str(driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/p').text).replace('\n', "<br>")
        except:
            pass
        try:
            nome = driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[1]/div[2]/h1').text
        except:
            pass
        try:
            image = driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[1]/div[1]/div[2]/img').get_attribute('src')
        except:
            pass
        try:
            pdf = driver.find_element('xpath', '//*[@id="root"]/div/div[3]/div[2]/div/div[2]/table[1]/tbody/tr[10]/td[2]/a').get_attribute('href')
        except:
            pdf= ""
            pass

        print(nome + '\t' + desc + '\t' + att + '\t' + dim + '\t' + image + '\t' + pdf + '\t' + link2)

        with open('arquivo_vedacid_v1.txt', 'a', encoding='utf-8') as txt:
            txt.write(nome + '\t' + desc + '\t' + att + '\t' + dim + '\t' + image + '\t' + pdf + '\t' + link2 + '\n')
            txt.close()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
