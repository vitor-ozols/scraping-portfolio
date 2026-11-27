from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

for r in range(1, 141):

    url1 = 'https://wmgindustria.com.br/produtos/page/' + str(r) + '/?post_type=product&s&product_cat=0&sFabr'
    driver.get(url1)
    time.sleep(4)

    image = ""
    desc = ""
    tabela = ""

    for rr in range(1, 50):

        xpath2 = '//*[@id="mm-0"]/div[10]/div/div/div[2]/table/tbody/tr[' + str(rr) + ']/td[1]'
        link = driver.find_element('xpath', xpath2).get_attribute('onclick')
        link = str(link).replace('location.href=\\', "").replace("\\","").replace("'","").replace('location.href=',"")
        driver.execute_script("window.open('');")
        driver.switch_to.window(driver.window_handles[1])
        driver.get(link)
        time.sleep(4)

        try:
            desc = str(driver.find_element('xpath', '//*[@class="col-lg-12 col-md-12 border-03"]').text).replace('\n', " | ")
        except:
            desc = ""
            pass
        try:
            tabela = teste = str(driver.find_element('xpath', '//*[@class="table-01"]').text).replace('\n', " | ")
        except:
            tabela = ""
            pass
        try:
            image = str(driver.find_element('xpath', '//*[@id="lightgallery"]/a').get_attribute('href')).replace('\n', "")
        except:
            image = ""
            pass

        escrever = desc + '\t' + tabela + '\t' + image + '\t' + link
        print(escrever)

        with open('teste.txt', 'a', encoding='utf-8') as txt:
            txt.write(escrever + '\n')
            txt.close()

        driver.close()
        driver.switch_to.window(driver.window_handles[0])
