import csv

with open('TEXTO.TXT', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        lista1 = str(r[1]).split()

        for rr in lista1:

            if rr.find("0") >-1 or rr.find("1") >-1 or rr.find("2") >-1 or rr.find("3") >-1 or rr.find("4") >-1 or rr.find("5") >-1 or rr.find("6") >-1 or rr.find("7") >-1 or rr.find("8") >-1 or rr.find("9") >-1:
                if rr.find(",") == -1:


                    print(r[0] + '\t' + rr)
