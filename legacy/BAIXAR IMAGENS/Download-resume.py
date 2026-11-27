import csv
import wget

#r[0] caminho url
#r[1] caminho imagem

dest = r'C:\Users\example-user\Desktop' + "\\"

with open('files.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        try:
            wget.download(r[0], (dest + r[1]))
            print("realizado " + str(r[0]))

        except:
            print('download não realizado - ' + str(r[0]))
            pass
