import pandas as pd
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from bs4 import BeautifulSoup
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def wait(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            driver.refresh()
            sleep(3)
            t = True

def wait_no_refresh(xpath):
    t = True
    while t == True:
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
            t = False
        except:
            sleep(3)
            t = True

def starter():
    driver.get('https://eshop.optibelt.com')
    sleep(3)
    wait('//body')
    hrefs = driver.find_elements('xpath', '//div[@class="gruppenKachelText"]//a')
    for href in hrefs:
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        while True:
            try:
                driver.get(href.get_attribute('href'))
                break
            except:
                pass
        sleep(5)
        try:
            cat2()
        except:
            cat1()
        driver.close()
        driver.switch_to.window(driver.window_handles[0])

def cat1():
    hrefs = driver.find_elements('xpath', '//div[@class="navKachelMehr"]//a')
    for href in hrefs:
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[2])
        url = href.get_attribute('href')
        driver.get(url)
        sleep(3)
        wait('//body')
        cat2()
        driver.close()
        driver.switch_to.window(driver.window_handles[1])

def cat2():
    inputs = driver.find_elements('xpath', '//div[@class="profilDetails"]//input[@type="radio"]')
    for input in inputs:
        input.click()
        sleep(3)
        wait('//table[@id="TABLE_1"]')
        for code in driver.find_elements('xpath', '//div[@class="listToDetail"]'):
            code.click()
            sleep(3),
            wait('//table[@id="TABLE_1"]')
            name = str(driver.find_element('xpath', '//div[@class="GroupHeader"]').text).replace('\n'," - ")
            image = driver.find_element('xpath', '//div[@class="groupInfoPictures"]//img[@class="GroupTilesGroupImage"]').get_attribute('src')
            table_1_atts = '//table[@id="TABLE_1"]//td[@class="ProductAttributeListLabel"]'
            table_1_values = '//table[@id="TABLE_1"]//td[@class="ProductAttributeListValue"]'
            table_2_atts = '//table[@id="TABLE_2"]//td[@class="ProductAttributeListLabel"]'
            table_2_values = '//table[@id="TABLE_2"]//td[@class="ProductAttributeListValue"]'
            table_3_atts = '//table[@id="TABLE_3"]//td[@class="ProductAttributeListLabel"]'
            table_3_values = '//table[@id="TABLE_3"]//td[@class="ProductAttributeListValue"]'
            table_4_atts = '//table[@id="TABLE_4"]//td[@class="ProductAttributeListLabel"]'
            table_4_values = '//table[@id="TABLE_4"]//td[@class="ProductAttributeListValue"]'
            try:
                table_1 = ""
                for ta1, tv1 in zip(driver.find_elements('xpath', table_1_atts), driver.find_elements('xpath', table_1_values)):
                    table_1 = table_1 + " | " + ta1.text + ": " + tv1.text
                table_1 = table_1[3:]
            except:
                table_1 = ""
            try:
                table_2 = ""
                for ta2, tv2 in zip(driver.find_elements('xpath', table_2_atts), driver.find_elements('xpath', table_2_values)):
                    table_2 = table_2 + " | " + ta2.text + ": " + tv2.text
                table_2 = table_2[3:]
            except:
                table_2 = ""
            try:
                table_3 = ""
                for ta3, tv3 in zip(driver.find_elements('xpath', table_3_atts), driver.find_elements('xpath', table_3_values)):
                    table_3 = table_3 + " | " + ta3.text + ": " + tv3.text
                table_3 = table_3[3:]
            except:
                table_3 = ""
            table_4 = ""
            try:
                for ta4, tv4 in zip(driver.find_elements('xpath', table_4_atts), driver.find_elements('xpath', table_4_values)):
                    table_4 = table_4 + " | " + ta4.text + ": " + tv4.text
                table_4 = table_4[3:]
            except:
                table_4 = ""

            to_write = name + '\t' + table_1 + '\t' + table_2 + '\t' + table_3 + '\t' + table_4 + '\t' + image + '\t' + driver.current_url
            with open('opt.txt','a', encoding='utf-8') as txt:
                txt.write(to_write)
                txt.close()
            driver.back()
            sleep(3)
            wait('//table[@id="TABLE_1"]')
            print(to_write)

if __name__ == "__main__":

    driver = webdriver.Chrome()
    starter()
