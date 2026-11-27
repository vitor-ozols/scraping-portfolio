import requests, time
from bs4 import BeautifulSoup
from datetime import datetime

url_exemplo = 'https://wwws.portoseguro.com.br/gerenciadorinterfaceweb/mapasSite_telaDetalhes.content?company=porto&type=ref&codigoPosto=152986'
url = 'https://wwws.portoseguro.com.br/gerenciadorinterfaceweb/mapasSite_telaDetalhes.content?company=porto&type=ref&codigoPosto='

for i in range(1, 999999):
    num = '{0:06}'.format(i)
    url1 = url + str(num)
    soup = BeautifulSoup(requests.get(url1).content, 'lxml')
    time.sleep(0.5)
    print(soup.prettify())

    a = ""
    a_temp = ""

    for r in range(0, 9999):
        try:
            a_temp = soup.find_all('dt')[r].text + ": " + soup.find_all('dd')[r].text
        except:
            break

        a = a_temp + " | " + a

    escrever = "Contador: " + str(num) + " | " + url1

    with open('Oficinas_Porto.txt', 'a', encoding='utf-8') as txt:
        txt.write(escrever + '\t' + a + '\n')
        txt.close()

    print(escrever + " | " + str(datetime.now()))
