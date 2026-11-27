import requests, csv, cv2


with open("lista_links.csv","r",encoding="utf-8") as lb:
    reader = csv.reader(lb,delimiter="\t")
    for linha in reader:
        with open(linha[0], 'wb') as imagem:
            resposta = requests.get(linha[1], stream=True)

            if not resposta.ok:
                print("Ocorreu um erro, status:" , resposta.status_code, " ".join(linha))
            else:
                for dado in resposta.iter_content(1024):
                    if not dado:
                        break
                    imagem.write(dado)
                print("Imagem salva! =)", " ".join(linha))
            imagem.close()
        try:
            im = cv2.imread(linha[0])
            cv2.imwrite(linha[0], im)
        except:
            pass
