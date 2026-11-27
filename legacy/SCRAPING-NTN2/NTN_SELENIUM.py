from selenium import webdriver
import time, csv

driver = webdriver.Chrome()


with open('links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    image = "NÃO ENCONTRADO"

    for r in reader:

        driver.get('https://wmgindustria.com.br/produtos/')

        driver.find_element('xpath', '//*[@id="s"]').send_keys(r[0])

        time.sleep(1)

        driver.find_element('xpath', '//*[@id="searchform"]/div[4]/button/i').click()

        time.sleep(5)

        try:
            image = driver.find_element('xpath', '//*[@id="lightgallery"]/a/div').get_attribute('style')
        except:
            try:
                driver.find_element('xpath', '//*[@id="mm-0"]/div[10]/div/div/div[2]/table/tbody/tr[1]/td[4]').click()
                time.sleep(5)
            except:
                image = "NÃO ENCONTRADO"
                pass
            pass

        print(str(r[0] + " | " + image))
