import cv2, csv, requests
import numpy as np

with open("lista_links.csv","r",encoding="utf-8") as lb:
    reader = csv.reader(lb,delimiter="\t")
    for linha in reader:

        try:
            url = linha[0]
            resp = requests.get(url, stream=True).raw
            image = np.asarray(bytearray(resp.read()), dtype="uint8")
            image = cv2.imdecode(image, cv2.IMREAD_COLOR)
            cv2.imwrite(linha[1], image)
            print('linha salva | ' + str(linha))
        except:
            print('ERRO | ' + str(linha))
            pass
