from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
import numpy as np
from random import choice
from scripts import telhanorte, leroymerlin, casa_e_construcao

def wait(xpath):
    t = True
    v = 0
    while t == True:
        v = v + 1
        if v >= 5:
            t = False
            break
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            time.sleep(5)
            t = True

def wait_and_check():
    while True:
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, '//img[@role="presentation"]')))
            check = True
            break
        except:
            pass
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, '//*[contains(text(),"Ver detalhes do produto")]')))
            check = True
            break
        except:
            pass
        try:
            WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, '//p[@role="heading"]')))
            check = False
            break
        except:
            pass
    return check

def sleeper():
    numbers = np.arange(2, 5, 0.1)
    time.sleep(choice(numbers))

def starter():
    driver.get('https://www.google.com.br/search?q=Furadeira+127V+Bosch&source=lnms&tbm=shop')
    sleeper()
    search()

def search():
    eans = open('eans.txt', encoding='utf-8').read().split('\n')
    i = 0
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    for ean in eans:
        i = i + 1
        if i >= n:
            open('contador.txt', 'w', encoding="utf8").write(str(i))
            xpath_input1 = '//input[@aria-label="Pesquisar"]'
            input_1 = driver.find_element(By.XPATH, xpath_input1)
            input_1.clear()
            time.sleep(0.5)
            input_1.send_keys(ean)
            time.sleep(0.5)
            input_1.send_keys(Keys.ENTER)
            sleeper()
            check = wait_and_check()
            if check == True:
                try:
                    url = driver.find_element(By.XPATH, '//a[@data-sh-gr="line"]').get_attribute('href')
                    compare(url, ean)
                except:
                    try:
                        driver.find_element(By.XPATH, '//*[contains(text(),"Ver detalhes do produto")]').click()
                        sleeper()
                        wait('//html')
                        url = driver.find_element(By.XPATH, '//*[contains(text(),"Comparar preços")]').get_attribute('href')
                        compare(url, ean)
                    except:
                        try:
                            url = driver.current_url
                            compare(url, ean)
                        except Exception as e:
                            print(e)
                            input('parou')

def compare(url, ean):
    file = 'SCRAPING.txt'
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    sleeper()
    driver.get(url)
    sleeper()
    wait('//a[@rel="noopener"]')
    gl_elements_dict = dict()
    gl_inside_elements = driver.find_elements(By.XPATH, '//a[@rel="noopener"]')
    for gl in gl_inside_elements:
        gl_elements_dict[gl.text] = gl.get_attribute('href')
    while True:
        try:
            next_page = driver.find_element(By.XPATH, '//*[contains(text(),"Próxima")]')
            next_page.click()
            sleeper()
            wait('//a[@rel="noopener"]')
            gl_inside_elements = driver.find_elements(By.XPATH, '//a[@rel="noopener"]')
            for gl in gl_inside_elements:
                gl_elements_dict[gl.text] = gl.get_attribute('href')
        except:
            break

    for page_product, url_product in gl_elements_dict.items():
        if 'Telhanorte' in page_product:
            driver.get(url_product)
            telhanorte.telhanorte(driver, ean, file)
        elif 'Leroy Merlin' in page_product:
            driver.get(url_product)
            leroymerlin.leroymerlin(driver, ean, file)
        elif 'C&C - Casa e Construção' in page_product:
            driver.get(url_product)
            casa_e_construcao.casa_e_construcao(driver, ean, file)
        #elif 'Copafer' in page_product:
        #    driver.get(url_product)
        #    a = "a"

    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    sleeper()

if __name__ == "__main__":
    options = Options()
    options.headless = True
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    driver = webdriver.Chrome(options=options)
    starter()
