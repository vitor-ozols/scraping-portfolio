from selenium import webdriver
import csv, time
driver = webdriver.Chrome()

with open('links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:

        driver.get(r[0])

        time.sleep(5)

        try:
            name = driver.find_element('xpath', '//*[@id="produto"]/h1').text
        except:
            name = ""
            pass

        try:
            cod_int = driver.find_element('xpath', '//*[@id="itensProd"]/p[2]').text
        except:
            cod_int = ""
            pass

        try:
            desc = str(driver.find_element('xpath', '//*[@id="aba0"]/p[2]').text).replace('\n', '<br>')
        except:
            desc = ""
            pass

        try:
            carac = str(driver.find_element('xpath', '//*[@id="aba1"]/p[2]').text).replace('\n', "<br>")
        except:
            carac = ""
            pass

        try:
            espec = str(driver.find_element('xpath', '//*[@id="aba1"]/p[2]').text).replace('\n', " | ")
        except:
            espec = ""
            pass

        try:
            infos = str(driver.find_element('xpath', '//*[@id="aba1"]').text).replace('\n', "<br>")
        except:
            infos = ""
            pass
        try:
            image = driver.find_element('xpath', '//*[@id="ex0"]/img[2]').get_attribute('src')
        except:
            image = ""
            pass

        escrever = name + '\t' + cod_int + '\t' + desc + '\t' + carac + '\t' + espec + '\t' + infos  + '\t' + image

        with open('cefeq_links_v1.txt', 'a', encoding='utf-8') as txt:
            txt.write(escrever + '\n')

        print(escrever)
