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

                    mouse.move(-2000, -2000)
                    time.sleep(0.4)
                    mouse.move(1187, 350)
                    mouse.click(pynput.mouse.Button.left)
                    time.sleep(10)
                    keyboard.press(pynput.keyboard.Key.enter)
                    time.sleep(15)
                    mouse.move(-2000, -2000)
                    time.sleep(0.4)
                    mouse.move(1340, 14)
                    mouse.click(pynput.mouse.Button.left)
                    time.sleep(1)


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
