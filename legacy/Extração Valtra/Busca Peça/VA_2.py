from os import environ as _legacy_environ
import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import time, json

def Wait(xpath):
    t = True
    ccc = 0
    while t == True:
        ccc = ccc + 1
        if ccc >= 5:
            t = False
            break
        try:
            print('Tentativa: ' + str(ccc))
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            time.sleep(3)
            t = True

def Wait_API(xpath):
    t = True
    ccc = 0
    while t == True:
        ccc = ccc + 1
        if ccc >= 10:
            t = False
            driver.close()
            driver.switch_to.window(driver.window_handles[2])
            break
        try:
            print('Tentativa: ' + str(ccc))
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(3)
            t = True

def Wait_Codes(xpath):
    t = True
    ccc = 0
    while t == True:
        ccc = ccc + 1
        if ccc >= 5:
            t = False
            break
        try:
            print('Tentativa: ' + str(ccc))
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            t = True

if __name__ == "__main__":

    options = webdriver.ChromeOptions()
    #options.add_argument('--headless')
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)

    driver.get("https://portal.example.invalid/web/sadp")

    mail, password = _legacy_environ['LEGACY_MAIL'], _legacy_environ['LEGACY_PASSWORD']
    xp_mail, xp_pass, xp_enter = '//input[@id="idToken1"]', '//input[@id="idToken2"]', '//input[@id="loginButton_0"]'

    Wait(xp_mail)
    driver.find_element('xpath', xp_mail).send_keys(mail), time.sleep(0.5)
    driver.find_element('xpath', xp_pass).send_keys(password), time.sleep(0.5)
    driver.find_element('xpath', xp_enter).click(), time.sleep(5)

    xp_red1 = '//span[contains(text(), "epsilon1")]'
    Wait(xp_red1)
    driver.find_element('xpath', xp_red1).click(), time.sleep(30)
    driver.switch_to.window(driver.window_handles[1])
    driver.find_element('xpath', '//li[@id="parts_search"]//a').click()

    codes = open('codes.txt').read().split('\n')

    i = 0
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    for code in codes:
        i = i + 1
        if i >= n:
            open('contador.txt', 'w', encoding="utf8").write(str(i))

            driver.find_element('xpath', '//input[@id="txt_searchParts"]').clear(), time.sleep(1)
            driver.find_element('xpath', '//input[@id="txt_searchParts"]').send_keys(code), time.sleep(5)

            Wait_Codes('//li[@class="list-group-item list-item-parts partresult active-li"]')
            try:
                driver.find_elements('xpath', '//*[contains(text(),"Mostrar Mais")]')[0].click()
                Wait_Codes('//i[@class="glyphicon glyphicon-chevron-down"]')
            except:
                pass
            try:
                driver.find_elements('xpath', '//i[@class="glyphicon glyphicon-chevron-down"]')[0].click()
                Wait_Codes('//*[contains(text(),"Mostrar páginas")]')
            except:
                pass
            try:
                driver.find_elements('xpath', '//*[contains(text(),"Mostrar páginas")]')[0].click()
                Wait_Codes('//a[@class="pageslist"]')
                url = driver.find_elements('xpath', '//a[@class="pageslist"]')[0].get_attribute('href')
            except:
                url = ""
                continue



            driver.execute_script("window.open('');")
            driver.switch_to.window(driver.window_handles[2])
            driver.get(url)

            xp_canvas = '//canvas'
            Wait(xp_canvas)

            try:

                driver.execute_script("location.reload(true);")
                Wait(xp_canvas)
                CategoriaFinal = driver.find_element('xpath', '//span[@id="bookTitle"]').text
                Veiculo = driver.find_element('xpath', '//div[@class="breadcrumbvendor truncate"]//div[@style="float:right;"]').text
                CaminhoPag = driver.find_element('xpath', '//div[@class="breadcrumbleft truncate col-md-5 col-sm-5 col-xs-12"]').text
                Pagina = driver.find_element('xpath', '//span[@id="pageinfoheader"]').text

                #Tabela
                last_table = driver.find_element('xpath', '//*[@id="PartsListHeader"]').get_attribute('innerHTML')
                soup = BeautifulSoup(last_table, 'html.parser')
                df = pd.read_html(str(soup))[0].fillna("").astype('str')

                df = df.drop(columns=[
                    'Unnamed: 0',
                    'Unnamed: 1',
                    'Unnamed: 2',
                    'Unnamed: 3',
                    'Unnamed: 4',
                    'Unnamed: 5',
                    'Unnamed: 6',
                    'Unnamed: 7'
                ])

                url1 = str(driver.current_url)
                primary_data = url1[url1.find('/p/')+3:url1.find("?")]
                url2 = 'https://portal.example.invalid/editor/pic/'+ primary_data + '/0'
                url3 = 'https://portal.example.invalid/api/ZonesInfo/' + primary_data + '/0'

                df2 = pd.DataFrame({
                    'Categoria Final': [CategoriaFinal],
                    'Veiculo': [Veiculo],
                    'CaminhoPag': [CaminhoPag],
                    'Pagina': [Pagina],
                    'ImagemName':[primary_data],
                    'Url':[url1],
                    'Imagem':[url2]
                })

                table = (df2.join(df, how='right'))

                table['Categoria Final'].fillna(method='ffill', inplace=True)
                table['Veiculo'].fillna(method='ffill', inplace=True)
                table['CaminhoPag'].fillna(method='ffill', inplace=True)
                table['Pagina'].fillna(method='ffill', inplace=True)
                table['Imagem'].fillna(method='ffill', inplace=True)
                table["Url"].fillna(method='ffill', inplace=True)
                table["Imagem"].fillna(method='ffill', inplace=True)


                driver.execute_script("window.open('');")
                driver.switch_to.window(driver.window_handles[3])
                driver.get(url3)
                time.sleep(2)
                Wait_API('/html/body/pre')
                table_json = driver.find_element('xpath', '/html/body/pre').text
                soup2 = BeautifulSoup(table_json, 'html.parser')
                data = json.loads(str(soup2))
                df_j = pd.DataFrame(data['zones'], dtype=str).astype(str)
                df_j = df_j.rename(columns={'id':'Artigo'})

                table = table[table['Número da Peça'] != table['DescriçãoComentarios']]

                try:
                    table["Artigo"] = pd.to_numeric(table["Artigo"])
                    df_j["Artigo"] = pd.to_numeric(df_j["Artigo"])
                except:
                    pass

                try:
                    table = table.merge(df_j, on='Artigo', how='left')
                except:
                    pass
                table.to_csv("extracao_valtra.csv", mode='a', sep='\t')
                driver.close()
                time.sleep(1)
                driver.switch_to.window(driver.window_handles[2])
                time.sleep(1)
                driver.close()
                time.sleep(3)
                driver.switch_to.window(driver.window_handles[1])
                print("Páginas: "+ str(i) + " | " + str(driver.current_url))

                import os, subprocess
                del_dir = r'c:\windows\temp'
                pObj = subprocess.Popen('del /S /Q /F %s\\*.*' % del_dir, shell=True, stdout = subprocess.PIPE, stderr= subprocess.PIPE)
                rTup = pObj.communicate()
                rCod = pObj.returncode
                if rCod == 0:
                    print("Success: Cleaned Windows Temp Folder")
                else:
                    print('Fail: Unable to Clean Windows Temp Folder')
            except:
                pass
