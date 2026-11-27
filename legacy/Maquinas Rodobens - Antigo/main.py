
contador = 0
with open('resultado-maisvendidos2010a2020-26-08-2021.txt', mode='r', encoding='utf-8') as txt_l:
    for linha in txt_l:
        contador += 1
        if contador >= 1000000 or contador == 1:
            with open('parte2.txt', mode='a', encoding='utf-8') as r:
                r.write(linha[:-1] + '\n')
                r.close()
        # temp = linha[:-1].split('\t')
        # print(linha)
    txt_l.close()
