import requests
import csv
from bs4 import BeautifulSoup
import time

# Códigos de serviço
# 'SEDEX10 = 40215;
# 'SEDEXACOBRAR' = 40045;
# 'SEDEX' = 40010;
# 'PAC' = 41106;

with open('dados.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:

        CEP0 = r[5]
        CEP1 = r[6]
        PESO = r[3]
        COMPRIMENTO = r[2]
        ALTURA = r[0]
        LARGURA = r[1]
        SERVICO = str(41106)
        VALORD = 0

        link = 'http://ws.correios.com.br/calculador/CalcPrecoPrazo.aspx?nCdEmpresa=&sDsSenha=&sCepOrigem=' + CEP0 + '&sCepDestino=' + CEP1 + '&nVlPeso=' + PESO + '&nCdFormato=1&nVlComprimento=' + COMPRIMENTO + '&nVlAltura=' + ALTURA + '&nVlLargura=' + LARGURA + '&sCdMaoPropria=n&nVlValorDeclarado=' + str(VALORD) + "&sCdAvisoRecebimento=n&nCdServico=" + SERVICO + "&nVlDiametro=0&StrRetorno=xml"

        resposta = requests.get(link)
        data = resposta.content
        soup = BeautifulSoup(data, 'xml')

        VALOR = soup.find_all("Valor")
        time.sleep(0.2)

        #print(link)
        print(str(VALOR).replace("[<Valor>", "").replace('</Valor>]', "") + ' Stock ID:' + str(r[7]) )

        with open('fretes.txt', 'a', encoding='utf-8') as txt:
            txt.write(str(VALOR).replace("[<Valor>", "").replace('</Valor>]', "") + '\t' +  ' Stock ID:' + str(r[7]) + '\n' )
            txt.close()
