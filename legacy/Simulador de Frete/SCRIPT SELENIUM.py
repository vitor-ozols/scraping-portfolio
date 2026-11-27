from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time, csv

driver = webdriver.Chrome()
driver.maximize_window()

with open('dados.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:

        try:
            driver.get('http://www2.correios.com.br/sistemas/precosPrazos/')
            driver.switch_to.window(driver.window_handles[0])
            r5 = driver.find_element('xpath', '/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[3]/form/div/div/span[3]/label/input')
            r5.clear()
            r5.send_keys(str(r[5]))

            r6 = driver.find_element('xpath', '/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[3]/form/div/div/span[5]/label/input')
            r6.clear()
            r6.send_keys(str(r[6]))

            driver.find_element('xpath', '/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[3]/form/div/div/span[7]/label/select').click()
            time.sleep(0.5)
            driver.find_element('xpath', '/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[3]/form/div/div/span[7]/label/select/option[16]').click()
            time.sleep(0.5)
            driver.find_element('xpath', '//*[@id="spanEmbalagemCaixa"]/label/select').click()
            time.sleep(0.5)
            driver.find_element('xpath', '//*[@id="spanEmbalagemCaixa"]/label/select/option[3]').click()
            time.sleep(0.5)

            r0 = driver.find_element('xpath', '//*[@id="spanAltura"]/label/input')
            r0.clear()
            r0.send_keys(str(r[0]))

            r1 = driver.find_element('xpath', '//*[@id="spanLargura"]/label/input')
            r1.clear()
            r1.send_keys(str(r[1]))

            r2 = driver.find_element('xpath', '//*[@id="spanComprimento2"]/label/input') # comprimento
            r2.clear()
            r2.send_keys(str(r[2]))

            driver.find_element('xpath', '//*[@id="spanServicoSelecionado"]/span[5]/label/select').click()
            time.sleep(0.5)

            xpath = '//*[@id="spanServicoSelecionado"]/span[5]/label/select/option[' + str(int(r[3]) + 2) +' ]'
            time.sleep(0.5)

            driver.find_element('xpath', xpath).click()

            sub = driver.find_element_by_xpat('/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[3]/form/div/div/div[8]/input')
            sub.click()
            time.sleep(1)
            driver.switch_to.window(driver.window_handles[1])

            # muda tab

            PRECO = driver.find_element('xpath', '/html/body/div[1]/div[3]/div[2]/div/div/div[2]/div[2]/div[2]/table/tfoot/tr/td').text
            print("STOCK ID: " + str(r[7]) + '\t' + PRECO)
            driver.close()

            driver.switch_to.window(driver.window_handles[0])

            with open('fretes_16_09_v3.txt', 'a', encoding='utf-8') as txt:
                txt.write("STOCK ID: " + str(r[7]) + '\t' + PRECO + '\n' )
                txt.close()


        except:
            pass
