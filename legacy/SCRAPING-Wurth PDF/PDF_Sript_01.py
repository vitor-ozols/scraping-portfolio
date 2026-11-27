from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()

driver.get('http://portal.example.invalid/Relatorio/2020-09/2020-09-29/Wurth/TOTAL_RANGE.pdf')

teste = teste

teste2 = driver.find_element('xpath', '//*[@id="plugin"]').send_keys(Keys.CONTROL + F)
