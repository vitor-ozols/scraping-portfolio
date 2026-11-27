import csv

data = r'C:\Users\example-user\PycharmProjects\pythonProject\Google Maps\data.txt'

with open('dados1.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    r = open(data, 'r', encoding="utf8").read().split('\n')

    for rr in reader:
        for rrr in r:

            if str(rr[1]).find(rrr) > -1:
                print(rr[0] + '\t' + rrr)

                with open('procv.txt', 'a', encoding="utf-8") as note:
                    note.write(rr[0] + '\t' + rrr + '\n')
                    note.close()
                break
