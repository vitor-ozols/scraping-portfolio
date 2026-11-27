import pdfplumber, csv
import pandas as pd
from tabulate import tabulate

listas = [""]

l = pd.DataFrame(listas)

with pdfplumber.open(r'D:\Python\GTS\PDF\LISTA\0000000000 - PL GREENSYSTEM.pdf') as pdf:

    #lista paginação
    pages = pdf.pages
    for pg in pages:

        text = str(pg.extract_text())
        text = ' '.join(text.split())

        tables = pg.extract_tables()

        for i in tables:

            t = pd.DataFrame(i)
            print(tabulate(t, headers='keys', tablefmt="pipe"), print(text))
