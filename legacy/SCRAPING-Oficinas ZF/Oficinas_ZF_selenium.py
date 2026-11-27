from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

for r in range(1, 28):                          # for estados
    for rr in range(1, 99999):                   # for cidades

        driver.get('https://oficinaszfprotech.com.br/oficinas/busca?')
        time.sleep(4)

        driver.find_element('xpath', '/html/body/main/section/div/header/div[2]/a').click()  # click botao pesquisa
        driver.find_element('xpath', '//*[@id="search-workshop-modal"]/div/div/div/div[2]/div/form/div[1]/div/div[1]').click()  # click botao estado
        xpath_estado = '//*[@id="search-workshop-modal"]/div/div/div/div[2]/div/form/div[1]/div/div[2]/div/div[' + str(r) + ']'
        driver.find_element('xpath', xpath_estado).click()

        time.sleep(2)

        driver.find_element('xpath', '//*[@id="search-workshop-modal"]/div/div/div/div[2]/div/form/div[2]/div/div[1]/input').click()
        xpath_cidade = '//*[@id="search-workshop-modal"]/div/div/div/div[2]/div/form/div[2]/div/div[2]/div/div[' + str(rr) + ']'
        try:
            driver.find_element('xpath', xpath_cidade).click()
        except:
            break

        time.sleep(1)
        driver.find_element('xpath', '//*[@id="search-workshop-modal"]/div/div/div/div[2]/div/form/div[5]/button').click() # clica em buscar
        time.sleep(6)



        for rrr in range(1, 99999):

            xpath_oficina = '/html/body/main/section/div/div/div/div[2]/div/div[2]/div[2]/ul/li[' + str(rrr) + ']/div/div[2]/div/a'

            try:
                url = driver.find_element('xpath', xpath_oficina).get_attribute('href')
            except:
                try:
                    driver.find_element('xpath', '/html/body/main/section/div/div/div/div[2]/div/div[2]/div[2]/div/a').click()
                    time.sleep(5)
                    url = driver.find_element('xpath', xpath_oficina).get_attribute('href')
                except:
                    break

            driver.execute_script("window.open('');")
            driver.switch_to.window(driver.window_handles[1])
            driver.get(url)
            time.sleep(4)

            try:
                name = driver.find_element('xpath', '/html/body/main/section/div[1]/div[3]/div[1]/div[1]/header/h1').text
            except:
                name = ""
                pass

            try:
                infos = str(driver.find_element('xpath', '/html/body/main/section/div[2]/div/div[1]/div[1]/div').text).replace("\n", "")
            except:
                infos = ""
                pass

            try:
                cont = str(driver.find_element('xpath', '/html/body/main/section/div[2]/div/div[1]/div[2]').text).replace('\n', " | ")
            except:
                cont = ""
                pass

            try:
                serv = str(driver.find_element('xpath', '/html/body/main/section/div[2]/div/div[2]').text).replace('\n', " | ")
            except:
                serv = ""
                pass

            escrever = name + '\t' + infos + '\t' + cont + '\t' + serv

            print(escrever)

            with open('arquivo_vedacid_v1.txt', 'a', encoding='utf-8') as txt:
                txt.write(escrever + '\n')
                txt.close()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
