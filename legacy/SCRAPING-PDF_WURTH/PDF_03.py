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

                #i = i + 1


                #extrai texto do PDF
                text = str(pg.extract_text())

                text = text.replace('Descrição do Produto', '@@@$$$Descrição do Produto:<br><br>')
                text = text.replace('Descrição do produto', '@@@$$$Descrição do Produto:<br><br>')
                text = text.replace('Características', '<br><br>Características:<br><br>')
                text = text.replace('Aplicações', '<br><br>Aplicações:<br><br>')
                text = text.replace('PRINCIPAIS VANTAGENS', '<br><br>Principais Vantagens:<br><br>')
                text = text.replace('PRODUTOS ASSOCIADOS', '<br><br>Produtos Associados:<br><br>')
                text = text.replace('Restrições de uso', "<br><br>Restrições de uso:<br><br>")
                text = text.replace('Modo de usar', "<br><br>Modo de usar<br><br>")
                text = text.replace("•",";<br>- ")
                text = text.replace("  ", " ")
                text = text.replace('\r;<br- ',";<br>- ").replace('\n;<br>- ',';<br>- ' )
                text = text.replace('\r\n;<br- ', ";<br>- ").replace('\n\r;<br>- ', ';<br>- ')
                text = text.replace(" ;",";")
                text = text.replace("<br>;<br>","<br>").replace('.;',';')
                text = text.replace(". <br><br>",".<br><br>")
                text = ' '.join(text.split())
                text = text.replace("Todos os dados e especificações aqui referidos","|Todos os dados e especificações aqui referidos")
                text = text.replace("Para mais informações por favor, contate", "@@@$$$Para mais informações por favor, contate")
                text = text.replace('www.wurth.com.br',"www.wurth.com.br@@@$$$")

                print(text)

                tables = pg.extract_tables()

                for i in tables:

                    t = pd.DataFrame(i)
                    print(tabulate(t, headers='keys', tablefmt="pipe"))

#                    if str(tabulate(t, headers='keys', tablefmt="pipe")).find('Cód. Wurth') >-1:


#                       with open('tabelas.txt','a', encoding='utf-8') as tx:
#                            tx.write(tabulate(t, headers='keys', tablefmt="pipe") + '\n')
#                            tx.close()

#                        l = (l.append(t, ignore_index=True))

#l.to_excel('datadatadata.xlsx')'''
