from correios_frete import *
from correios_frete.constants import CAIXA_PACOTE
from correios_frete.constants import SEDEX, PAC
import csv



package = Package(formato=CAIXA_PACOTE)

with open('dados.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:

        package.add_item(
            height = (r[0]),
            widht = (r[1]),
            length = (r[2]),
            weight = (r[3]))

        client = Client(cep_origem = str(r[5]))

        servicos = client.calc_preco(package, str(r[6]), PAC)

        print(servicos)
