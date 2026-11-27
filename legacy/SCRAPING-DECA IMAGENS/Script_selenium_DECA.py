from selenium import webdriver
import time, csv
from bs4 import BeautifulSoup
import wget

with open('deca.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    driver = webdriver.Chrome()

    for r in reader:
        URL = r[0]
        driver.get(URL)
        time.sleep(2)
        soup = BeautifulSoup(driver.page_source, "html.parser")

        try:
            driver.find_element('xpath', '//*[@id="sumario"]/div[2]/div[1]/div/div[2]/div[2]/img').click()
        except:
            try:
                driver.find_element('xpath', '//*[@id="sumario"]/div[2]/div[1]/div/div[1]/div[2]/img').click()
            except:
                pass
            pass

        time.sleep(1)

        src = ""

        try:
            image1 = driver.find_element('xpath', '//*[@id="modal-image-expand___BV_modal_body_"]/img')
            src = image1.get_attribute('src')
        except:
            pass
        print(src)

        wget.download(src, r[1])
