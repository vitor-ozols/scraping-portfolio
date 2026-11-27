import csv

with open('data1.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        a = r[6].split("|")

        for rr in a:

            if rr.find(")") > -1:
                escrever = r[0] + "\t" + r[1] + "\t" + r[2] + "\t" + r[3] + "\t" + r[4] + "\t" + r[5] + "\t" + rr

                print(escrever)

                with open('data3.csv' , 'a', encoding='utf-8') as t:
                    t.write(escrever + '\n')
                    t.close()
