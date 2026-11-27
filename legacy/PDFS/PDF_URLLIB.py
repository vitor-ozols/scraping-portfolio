import urllib.request
import csv

with open('lista_links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:
        try:
            url = str(r[0])
            urllib.request.urlretrieve(url, ('diretório' + str(r[1])))
            print(str(r[0]) + " | Ok ")
        except:
            print('link não existe' + ' | ' + str(r[0]))
            pass
