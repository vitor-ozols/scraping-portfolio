import csv
import wget


with open('lista_links.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        url = r[0] # r[0] é o Link para download

        try:
            wget.download(url, r[1]) # r[1] é o Diretório do download
            print(url)
        except:
            print("Link não existe - " + url)
            continue
