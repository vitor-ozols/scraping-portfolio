import csv

with open('codes2.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    for r in reader:
        with open('codes3.csv', 'r', encoding='utf-8', errors='ignore') as lp:
            reader2 = csv.reader(lp, delimiter="\t")
            for rr in reader2:
                a = str(rr[1]).find(str(r[0]))
                if a > -1:
                    escrever = rr[0] + '\t' + rr[1] + '\t' + r[0]
                    print(escrever)
                    with open('codigoswurth_ozols.txt', 'a', encoding='utf-8') as txt:
                        txt.write(escrever + '\n')
                        txt.close()
        lp.close()
