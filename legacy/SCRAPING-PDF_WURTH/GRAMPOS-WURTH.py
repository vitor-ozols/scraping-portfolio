import astropy.wcs.docstrings
import pdfplumber, csv
import pandas as pd
from tabulate import tabulate

path = 'CATÁLOGO COMPLETO_bx.pdf'
lista_negra = ""

with pdfplumber.open(path) as pdf:
    pages = pdf.pages

    for pg in pages:

        with open('codigos.txt', 'r', encoding='utf-8', errors='ignore') as lb:
            reader = csv.reader(lb, delimiter="\t")

            for r in reader:

                #print(str(r[0]))

                text = str(pg.extract_text())

                if r[0] in text:

                    l0 = text.find(r[0])

                    l1 = text[:l0].rfind('Cód. Wurth')
                    l2 = l0 + text[l0:].find('Cód. Wurth')

                    if l2 == l0 - 1:
                        l2 = len(text)

                    t2 = text[l1:l2]



                    '''l1 = text.find(r[0])
                    l2 = text.rfind('Cód. Wurth', l1)
                    l3 = text.find('Cód. Wurth', l1)

                    t2 = text[l1-l2:l1+l3]'''

                    t2 = " ".join(t2.split())

                    with open('pdf_grampos.txt' , 'a', encoding='utf-8') as tx:
                        tx.write(r[0] + '\t' + t2 + '\n')
                        tx.close()

                    print(str(r[0]) + '\t' + t2)
