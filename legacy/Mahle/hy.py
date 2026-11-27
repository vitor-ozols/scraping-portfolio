import csv, cv2, numpy, os, pynput, pyperclip, pytesseract, time
from PIL import Image, ImageGrab, ImageChops
from datetime import datetime

keyboard = pynput.keyboard.Controller()
mouse = pynput.mouse.Controller()

def trim2(im):
    try:
        # img = cv2.imread('temp.jpg')  # Read in the image and convert to grayscale
        img = numpy.array(im)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = 255 * (gray < 250).astype(numpy.uint8)  # To invert the text to white
        coords = cv2.findNonZero(gray)  # Find all non-zero points (text)
        x, y, w, h = cv2.boundingRect(coords)  # Find minimum spanning bounding box
        rect = img[y:y + h, x:x + w]  # Crop the image - note we do this on the original image
        # cv2.imwrite("temp.jpg", rect)  # Save the image
        # img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        im = Image.fromarray(rect)
        borda = 20
        bg = Image.new("RGB", (int(im.size[0] + borda), int(im.size[1] + borda)), (255, 255, 255))
        bg.paste(im, (int(borda/2), int(borda/2)))
        return bg
    except Exception as e:
        print(e)
        pass
    return im


def Resize_rate_and_Square(image, size_rate):
    size_x = image.size[0]
    size_y = image.size[1]
    if (size_x/size_y) >= size_rate:
        new_size_x = int(size_x)
        new_size_y = int(size_x/size_rate)
    else:
        new_size_x = int(size_rate*size_y)
        new_size_y = int(size_y)
    if new_size_x > new_size_y:
        size_square = new_size_x
    else:
        size_square = new_size_y
    x_0 = int((size_square - size_x) / 2)
    y_0 = int((size_square - size_y) / 2)
    background = Image.new('RGB', (size_square, size_square), (255, 255, 255))
    background.paste(image, (x_0, y_0))
    return background


if __name__ == '__main__':
    i = 1
    # path = os.getcwd() + '\\' + 'imagens_HF' + '\\'
    time.sleep(7)
    # pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
    with open('lista.csv', 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")
        for r in reader:
            if i >= 1:
                keyboard.type(r[0])
                time.sleep(0.3)
                keyboard.press(pynput.keyboard.Key.enter)
                time.sleep(3)

                loop = 0
                fazer = True
                paste_temp = ''
                while True:
                    # loop infinito para achar na primeira, segunda, terceira ou demais linhas
                    incremento = 17.25

                    time.sleep(0.1)
                    mouse.move(-2000, -2000)
                    time.sleep(0.1)
                    mouse.move(189, int(196 + loop*incremento))
                    time.sleep(0.1)
                    mouse.click(pynput.mouse.Button.right)
                    time.sleep(2)

                    mouse.move(-2000, -2000)
                    time.sleep(0.1)
                    mouse.move(250, int(209 + loop*incremento))
                    time.sleep(0.1)
                    mouse.click(pynput.mouse.Button.left)
                    time.sleep(0.7)
                    if pyperclip.paste() == r[0]:
                        fazer = True
                        break
                    if paste_temp == str(pyperclip.paste()):
                        fazer = False
                        break
                    paste_temp = str(pyperclip.paste())
                    loop += 1

                if fazer:
                    num_fig = 1
                    arquivo = r'C:\Users\example-user\Google Drive\Compartilhado\Mahle\imagens' + '\\' + r[0] + '.jpg'
                    num_fig += 1
                    mouse.move(-2000, -2000)
                    time.sleep(0.4)
                    mouse.move(1190, 220)
                    mouse.click(pynput.mouse.Button.left)
                    time.sleep(0.4)
                    mouse.move(-2000, -2000)
                    time.sleep(2)
                    imagem = ImageGrab.grab(bbox=(220, 50, 1145, 717)) # x 0 ate 1365 /2 = 682,5 | y 0 ate 767 /2 = 383,5
                    image = cv2.cvtColor(numpy.array(imagem), cv2.COLOR_RGB2BGR)  # pega do pil e passa pro cv2

                    img_transf = cv2.cvtColor(image, cv2.COLOR_BGR2YUV)
                    img_transf[:, :, 0] = cv2.equalizeHist(img_transf[:, :, 0])
                    image_contraste = cv2.cvtColor(img_transf, cv2.COLOR_YUV2BGR)

                    h0, w0, channels = image_contraste.shape  # pega o tamanho da imagem
                    gray = cv2.cvtColor(image_contraste, cv2.COLOR_BGR2GRAY)
                    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
                    cnts = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # pega todas formas geometricas
                    cnts = cnts[0] if len(cnts) == 2 else cnts[1]
                    for c in cnts:
                        x, y, w, h = cv2.boundingRect(c)  # coordenadas das formas geometricas
                        #cv2.putText(image, str(w), (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (36, 255, 12), 2) # esse desenha o verde na imagem
                        if x and y != 0 and x < w0/2 and y < h0/2 and h0 != h and w0 != w and (x + w) > w0 / 2 and (y + h) > h0 / 2 and h > 70 and w > 70:  # condiÃ§Ãµes para o recorte
                            # mÃ©todo cv2
                            """
                            # image = cv2.cvtColor(numpy.array(imagem), cv2.COLOR_RGB2BGR)  # pega do pil e passa pro cv2
                            cv2.rectangle(image, (x, y), (x + w, y + h), (255, 255, 255), 5)  # borda branca 5px
                            cv2.rectangle(image, (x, y), (x + w, y + 10), (255, 255, 255), 15)  # faixa branca no topo 25px
                            image = image[y:h + y, x:w + x]  # recorta imagem nas coordenadas do quadrado
                            image = Image.fromarray(image)
                            image = trim2(image)
                            image = Resize_rate_and_Square(image=image, size_rate=1)
                            image.save(arquivo)
                            # cv2.imshow('image', image)
                            # cv2.waitKey()
                            #cv2.imwrite(arquivo, image)
                            """
                            imagem = imagem.crop((x, y + 25, w + x, h + y))
                            imagem = trim2(imagem)
                            imagem = Resize_rate_and_Square(image=imagem, size_rate=1)
                            imagem.save(arquivo)
                            break
                    print('Ok - i = ' + str(i) + ' - ' + ' | '.join(r) + ' - ' + str(datetime.now()))
                else:
                    print('Erro - i = ' + str(i) + ' - ' + str(pyperclip.paste()) + ' - ' + ' | '.join(r) + ' - ' + str(datetime.now()))
                    with open('Erros_Fab_xxx_26-05-2021.txt', 'a', encoding='utf-8') as txt:
                        txt.write('Erro' + '\t' + str(datetime.now()) + '\t' + str(pyperclip.paste()) + '\t' + '\t'.join(r) + '\n')
                        txt.close()

                # voltar
                time.sleep(0.1)
                mouse.move(-2000, -2000)
                time.sleep(0.1)
                mouse.move(1275, 100)
                time.sleep(0.1)
                mouse.click(pynput.mouse.Button.left)
                time.sleep(1.7)

                # limpar
                time.sleep(0.1)
                mouse.move(-2000, -2000)
                time.sleep(0.1)
                mouse.move(929, 259)
                time.sleep(0.1)
                mouse.click(pynput.mouse.Button.left)
                time.sleep(2)

            i += 1
