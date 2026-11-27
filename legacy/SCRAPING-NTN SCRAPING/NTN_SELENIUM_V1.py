import time, csv
from selenium import webdriver
from bs4 import BeautifulSoup

driver=webdriver.Chrome()

with open('codigos.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:
        driver.get("https://eshop.ntn-snr.com/pt/Home-e-Shop-11970.html")
        driver.find_element('xpath', '//*[@id="solrsearch"]').send_keys(r[0])
        time.sleep(10)

        imagem = ""

        for cod in range(1,20):
            xpath='//*[@id="b_11"]/form/div[1]/div/div/div[1]/ul/li['+str(cod)+']/a'
            try:
                link=driver.find_element('xpath', xpath).get_attribute('href')
            except:
                break
            driver.execute_script("window.open('');")
            driver.switch_to.window(driver.window_handles[1])
            driver.get(link)
            time.sleep(4)
            soup = BeautifulSoup(driver.page_source, 'lxml')

            code = driver.find_element('xpath', '//*[@id="productPageHeader"]/div[1]/div[1]/div/h1/span').text

            try:

                imagem = soup.find_all('a', attrs={'class':'lightbox'})
                im = ""
                im_temp = ""

                for rr in imagem:
                    im_temp = rr['href']
                    im = im_temp + " | " + im
            except:
                im = "NÃO ENCONTRADO"
                pass

            escrever = code + '\t' + str(r[0]) +'\t' + link + '\t' + im

            print(escrever)

            driver.close()
            driver.switch_to.window(driver.window_handles[0])

            with open('scraping_imagens.txt', 'a', encoding='utf-8') as txt:
                txt.write(escrever + '\n')
                txt.close()
