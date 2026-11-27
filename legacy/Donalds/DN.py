import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json, csv

def Wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:

            driver.refresh()
            time.sleep(3)
            t = True

if __name__ == "__main__":

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)

    with open('lista_links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")

        for r in reader:

            driver.get(r[0])
            time.sleep(3)

            Wait('//*[@id="zoom0"]')
            #Botões:
            Botoes_Xpath = [
                '//button[@id="showMoreProductSpecsButton"]',
                '//button[@id="showAllCrossReferenceListButton"]',
                '//button[@id="showMorePdpListButton"]'
            ]

            for bx in Botoes_Xpath:
                try:
                    driver.find_element('xpath', bx).click()
                except:
                    pass

            # Lista Atributos
            try:
                att_table1= driver.find_element('xpath', '//div[@class="container productSpecsSection productAttrSection"]').get_attribute('innerHTML')
                soup = BeautifulSoup(att_table1, 'html.parser')
                df1 = pd.read_html(str(soup))[0]
                df1['concat'] = df1[0] + ": " + df1[1]
                Lista_Atributos = df1['concat'].tolist()
            except:
                Lista_Atributos = ""

            # Referencia Cruzada
            try:
                att_table2 = driver.find_element('xpath', '//div[@class="applicationPartCrossReferenceSectionDiv"]').get_attribute('innerHTML')
                soup2 = BeautifulSoup(att_table2, 'html.parser')
                df2 = pd.read_html(str(soup2))[0]
                df2['concat'] = df2['Nome do fabricante'] + ": " + df2['Nº da peça do fabricante']
                Lista_Cross_Ref = df2['concat'].tolist()
            except:
                Lista_Cross_Ref = ""

            # Peças de Equipamento
            try:
                att_table2 = driver.find_element('xpath', '//div[@class="applicationPartSectionDiv"]').get_attribute('innerHTML')
                soup = BeautifulSoup(att_table2, 'html.parser')
                df = pd.read_html(str(soup))[0]
                df['concat'] = "Equipamento: " + df['Equipamento'] + " | Ano: " + df["Ano"] + " | Tipo do equipamento: " + df['Tipo do equipamento'] + " | Opções do equipamento: " + df['Opções do equipamento'] + " | Motor: " + df["Motor"] + " | Engine Option: " + df["Engine Option"]
                Pecas_Equip = df['concat'].tolist()
            except:
                Pecas_Equip = ""

            try:
                code = driver.find_element('xpath', '//*[@id="productPageProductNumber"]').text
            except:
                code = ""
            try:
                name = driver.find_element('xpath', '//div[@class="prodSubTitle hidden-xs"]').text
            except:
                name = ""
            try:
                desc = driver.find_elements('xpath', '//div[@class="prodDesc"]//div')[0].text
            except:
                desc = ""
            try:
                img = driver.find_element('xpath', '//*[@id="zoom0"]').get_attribute('href')
            except:
                img = ""

            cat = driver.find_elements('xpath', '//a[@class="attrTextLeft attrText"]')
            categoria = ""
            for c in cat:
                categoria = categoria + " > " + c.text

            escrever = code + "\t" + name + "\t" + desc + "\t" + categoria + '\t' + img + '\t' + str(Lista_Atributos) + '\t' + str(Lista_Cross_Ref) + '\t' + str(Pecas_Equip) + '\t' + str(driver.current_url)

            print(escrever)
            with open('donalds1.txt','a', encoding='utf-8') as txt:
                txt.write(escrever + '\n')
                txt.close()
