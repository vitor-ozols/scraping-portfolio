import pikepdf
import csv

with open('pdfs.csv', 'r', encoding='utf-8', errors='ignore') as lb:

    reader = csv.reader(lb, delimiter="\t")

    for r in reader:
        try:
            pdf = pikepdf.open(r[0])
            pdf.save(r[1])
            print(str(r[1]))
        except:
            print("deu ruim no arquivo " + str(r[1]))
            pass
