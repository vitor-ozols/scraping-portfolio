import pdfplumber, csv
import pandas as pd
from tabulate import tabulate

codes = open('list.txt', encoding='utf-8').read().split('\n')

with pdfplumber.open('voss_catalogue_brazilian_web.pdf') as pdf:
    pages = pdf.pages
    i = 0
    for pg in pages:
        i = i + 1
        print(str(i))
        for code in codes:
            text = str(pg.extract_text())
            if code in text:
                print(code, " | Página: " + str(i))


'''        tables = pg.extract_tables()
        for i in tables:
            t = pd.DataFrame(i)
            shape = t.shape
            if ", 1)" not in shape and ", 3)":
                print(tabulate(t, headers='keys', tablefmt="pipe"))
                t.to_csv('tabelas.csv', sep='\t' ,encoding='utf-8', mode="a")
'''
