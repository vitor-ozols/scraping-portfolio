from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import ElementNotInteractableException
import time


url = 'https://am.boschcarservice.com/br/pt/localizador-de-oficinas/'
driver = webdriver.Chrome()
driver.maximize_window()
driver.get(url)
time.sleep(60)

try:
    driver.find_element('xpath', '/html/body').send_keys(Keys.ESCAPE)
except:
    pass

time.sleep(0.2)

for r in range(1, 911):
    try:
        xpath = '//*[@id="idMainListContainer"]/aa-dxt-dl-store-result-panel[' + str(r) + ']/div'
        element = driver.find_element('xpath', xpath)
        driver.execute_script("arguments[0].click();", element)
        time.sleep(4)
    except NoSuchElementException:
        driver.find_element('xpath', "//*[@class='A-Button A-Button--default  A-Button--regular']").click()
        time.sleep(4)
        try:
            xpath = '//*[@id="idMainListContainer"]/aa-dxt-dl-store-result-panel[' + str(r) + ']/div'
            element = driver.find_element('xpath', xpath)
            driver.execute_script("arguments[0].click();", element)
            time.sleep(4)
        except ElementNotInteractableException:
            pass

        nome = driver.find_element('xpath', '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[1]/div[1]').text
        end = str(driver.find_element('xpath', '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[3]/div').text).replace("\n", " | ")
        tel = driver.find_element('xpath', '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[4]/a-link-dynamic[1]/div/a/span').text
        mail = driver.find_element('xpath', '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[4]/a-link-dynamic[4]/div/a/span').text

        escrever = nome + '\t' + end + '\t' + tel + '\t' + mail

        print(escrever)

        driver.find_element('link text', 'Voltar ao menu principal').click()

        time.sleep(2)
