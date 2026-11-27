import pdfplumber, csv
import pandas as pd
from tabulate import tabulate

listas = [""]

l = pd.DataFrame(listas)

with open('files.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:
        with pdfplumber.open(r[0]) as pdf:

            #lista paginação
            pages = pdf.pages

            i = 0

            for pg in pages:

                #extrai texto do PDF
                text = str(pg.extract_text())
                print(text)
                tables = pg.extract_tables()

                for i in tables:

                    t = pd.DataFrame(i)
                    print(tabulate(t, headers='keys', tablefmt="pipe"))
