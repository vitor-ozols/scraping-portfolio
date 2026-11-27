from selenium import webdriver
import time, csv

driver = webdriver.Chrome()


with open('links2.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    image = "NÃO ENCONTRADO"

    for r in reader:

        driver.get('http://temi.ind.br/resultadoBusca.asp?busca=codOrig&strBusca=' + str(r[0]))
        time.sleep(4)

        try:
            driver.find_element('xpath', '//*[@id="content"]/div[2]/div/div/div/div/div[2]/a').click()
        except:
            image = "NÃO ENCONTRADO"
            pass

        time.sleep(4)

        try:
            image = driver.find_element('xpath', '//*[@id="content"]/div[2]/div[1]/section/div/ul/li/img').get_attribute('src')
        except:
            image = "NÃO ENCONTRADO"
            pass

        try:
            texto = str(driver.find_element('xpath', '//*[@id="content"]/div[2]/div[2]').text).replace('\n', " | ")
        except:
            texto = "SEM DADOS"
            pass

        print(str(r[0]) + ' | ' + image + ' | ' + texto)
