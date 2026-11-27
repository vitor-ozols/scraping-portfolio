from selenium import webdriver
import csv, time

driver = webdriver.Chrome()

with open('list.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        driver.get(r[0])
        time.sleep(1)

        try:
            i1 = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[1]/figure/img').get_attribute('src')
        except:
            i1 = ""
        try:
            i2 = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[2]/figure/img').get_attribute('src')
        except:
            i2 = ""
        try:
            i3 = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[3]/figure/img').get_attribute('src')
        except:
            i3 = ""
        try:
            i4 = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[4]/figure/img').get_attribute('src')
        except:
            i4 = ""
        try:
            i5 = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[5]/figure/img').get_attribute('src')
        except:
            i5 = ""

        try:
            vid = driver.find_element('xpath', '//*[@id="root-app"]/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/span[3]/figure/iframe').get_attribute('src')
        except:
            vid = ""

        ecrever = r[0] + '|' + vid + "|" + i1 + "|" + i2 + "|" + i3 + "|" + i4 + "|" + i5

        print(ecrever)
