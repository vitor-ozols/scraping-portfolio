import pdfplumber, csv
import pandas as pd
from tabulate import tabulate

listas = [""]
l = pd.DataFrame(listas)

with pdfplumber.open('ugly_rotated2.pdf') as pdf:
    #lista paginação
    pages = pdf.pages
    for pg in pages:

        text = str(pg.dedupe_chars(tolerance=0).extract_text())
        text = ' '.join(text.split())

        print(text)
        tables = pg.dedupe_chars(tolerance=0).extract_tables()

        for i in tables:

            df = pd.DataFrame(i)
            df = df.replace("Bolt\nSize\nIn.",'Bolt Size In.')
            df = df.replace("Shaft \nDiam.",'Shaft\nDiam.')
            headers = df.iloc[0]
            new_df = pd.DataFrame(df.values[1:], columns=headers)

            print(tabulate(df, headers='keys', tablefmt="pipe"))

                #l = (l.append(t, ignore_index=True))
