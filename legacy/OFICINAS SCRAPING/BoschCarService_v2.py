from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import StaleElementReferenceException

url = 'https://am.boschcarservice.com/br/pt/localizador-de-oficinas/'
driver = webdriver.Chrome()
driver.maximize_window()
driver.get(url)
time.sleep(60)

driver.find_element('xpath', '/html/body').send_keys(Keys.ESCAPE)
time.sleep(0.2)

for rr in range(1,46):
    e = driver.find_element('xpath', "//*[@class='A-Button A-Button--default  A-Button--regular']")
    webdriver.ActionChains(driver).move_to_element(e).click(e).perform()
    time.sleep(4)

lista = driver.find_elements('xpath', "//*[@class='M-DealerLocatorListItem col-xs-12 M-DealerLocatorItem']")

for r in range(1, 911):

    try:
        xpath = '//*[@id="idMainListContainer"]/aa-dxt-dl-store-result-panel[' + str(r) + ']/div'
        element = driver.find_element('xpath', xpath)
        webdriver.ActionChains(driver).move_to_element(element).click(element).perform()
        time.sleep(4)

    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    try:
        nome = driver.find_element('xpath',
            '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[1]/div[1]').text
    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    try:
        end = str(driver.find_element('xpath',
            '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[3]/div').text).replace("\n", " | ")
    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    try:
        tel = driver.find_element('xpath',
            '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[4]/a-link-dynamic[1]/div/a/span').text
    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    try:
        mail = driver.find_element('xpath',
            '//*[@id="idMainListContainer"]/aa-dxt-dl-store-details/div/div/div[4]/a-link-dynamic[4]/div/a/span').text
    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    escrever = nome + '\t' + end + '\t' + tel + '\t' + mail

    print(escrever)

    with open('oficinasBosch_v1.txt', 'a', encoding='utf-8') as txt:
        txt.write(escrever + '\n')
        txt.close()

    try:
        c = driver.find_element('link text', 'Voltar ao menu principal')
        webdriver.ActionChains(driver).move_to_element(c).click(c).perform()
    except (NoSuchElementException, StaleElementReferenceException) as e:
        pass

    time.sleep(2)
