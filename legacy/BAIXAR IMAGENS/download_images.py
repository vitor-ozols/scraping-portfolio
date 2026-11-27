import csv
import wget
from PIL import Image
import os

#r[0] caminho url
#r[1] caminho imagem

dest = r'D:\Downloads\sk' + "\\"

with open('files.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        url = r[0] # r[0] é o Link para download
        o = 0
        while True:
            try:
                if str(r[0]).find('.png') >= 0:
                    wget.download(r[0], str(r[1]).replace('.jpg', '.png'))
                    img1 = Image.open(str(r[1]).replace('.jpg', '.png'))
                    img1.save(str(r[1]).replace('png', 'jpg'))
                    os.remove(str(r[1]).replace('.jpg', '.png'))
                    print(r[0], "Convertendo para JPG")
                    o = 1

                elif str(r[0]).find('.jpg') >= 0:
                    wget.download(r[0],(dest + r[1]))
                    print(r[0])
                    o = 1
            except:
                o = 0
                print('que merda')
                pass
            if o > 0:
                break
