import pdfplumber, csv

with open('files.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        with pdfplumber.open(r[0]) as pdf:

            pages = pdf.pages

            for pg in pages:

                text = pg.extract_text()

                print(text)




'''with pdfplumber.open(r'2019_LISTA-DE-CODIGOS_DECA-HYDRA.pdf') as pdf:

    with open('codes.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")

        for r in reader:
            o = 0
            for pg in range(0, 122):
                Pagina = pdf.pages[int(pg)]
                texto = Pagina.extract_text()
                a = str(texto).find(str(r[0]))
                if a > 1:
                    o = 1
                    print(str(r[0]) + " | Encontrado")
                    with open('TextoPDF_deca.txt', 'a', encoding='utf-8') as txt:
                        txt.write(texto + '\n')
                        txt.close()
                    break
            if o == 0:
                print(str(r[0]) + " | Não encontrado")
'''
