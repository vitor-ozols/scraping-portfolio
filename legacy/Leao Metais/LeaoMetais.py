from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import time, urllib

#def scrape():




driver = webdriver.Chrome()

start_urls = [
    'http://www.metaisleao.com.br/novo/pt/produtos/1',
    'http://www.metaisleao.com.br/novo/pt/produtos/2',
    'http://www.metaisleao.com.br/novo/pt/produtos/4',
    'http://www.metaisleao.com.br/novo/pt/produtos/5',
    'http://www.metaisleao.com.br/novo/pt/produtos/6'
]

for s_url in start_urls:

    driver.get(s_url)
    time.sleep(5)

    try:
        a, b = driver.find_element('xpath', '//*[@id="load"]'), True
    except:
        b = False

    while b == True:
        try:
            webdriver.ActionChains(driver).move_to_element(a).click(a).perform()
            time.sleep(5)
        except:
            b = False
            pass


driver.close()
