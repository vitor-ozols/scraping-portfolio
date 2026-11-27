import csv
import time
import pytesseract
from datetime import datetime
from pynput.keyboard import Key, Controller
from PIL import Image, ImageGrab

for ti in range(11):
    time.sleep(1)
    print(ti)

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
with open('CurvaC18.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter=";")
    keyboard = Controller()
    text_temp666 = -1
    im666 = ""
    im0 = ""
    im = ""
    t0 = ""
    escrever = ""
    t = ""
    text_temp0 = -1
    text_temp = -1
    text_temp1 = -1

    i = 0

    for r in reader:

        i = i + 1

        if i >= 25767:

            keyboard.type(r[0])
            time.sleep(0.5)
            keyboard.press(Key.enter)
            time.sleep(2)
            im = ImageGrab.grab(bbox=(558, 275, 793, 295))
            text_temp = str(pytesseract.image_to_string(im, lang='eng'))

            if text_temp.find('Selecionar o ntimero de identificagao (FIN)') > -1:
                keyboard.press(Key.esc)

            time.sleep(2)
            keyboard.press(Key.esc)

            time.sleep(2)
            keyboard.press(Key.f11)
            time.sleep(2)
            from pynput.mouse import Button, Controller

            mouse = Controller()
            mouse.move(-3000, -3000)
            time.sleep((0.5))
            mouse.move(200, 255)
            mouse.click(Button.left)
            time.sleep(0.2)
            keyboard.press(Key.backspace)
            time.sleep(0.2)
            from pynput.keyboard import Key, Controller

            keyboard.type(r[1])
            time.sleep(0.2)
            keyboard.press(Key.enter)
            time.sleep(2)
            im666 = ImageGrab.grab(bbox=(215, 225, 979, 552))

            text_temp666 = str(pytesseract.image_to_string(im666, lang='eng'))
            im666.save('teste3.jpg')

            #print(text_temp666)
            #print(text_temp666.find('agregado'))

            #print(text_temp666)

            if text_temp666.find('agregado') > -1 or text_temp666.find('agregedo') > -1:

                for g in range(4):
                    keyboard.press(Key.tab)
                    time.sleep(0.1)
                keyboard.press(Key.enter)

            time.sleep(6.2)
            im0 = ImageGrab.grab(bbox=(604, 346, 707, 366))

            text_temp0 = str(pytesseract.image_to_string(im0, lang='eng'))
            if text_temp0.find('Nada encontrado!') > -1:
                t = 'Não encontrado'
                escrever = str(r[0]) + '\t' + str(r[1]) + '\t' + str(t) + '\t' + str(datetime.now()) + '\t' + str(i)
                print(escrever)
                keyboard.press(Key.enter)
                time.sleep(0.2)
                keyboard.press(Key.esc)
                time.sleep(0.2)
                keyboard.press(Key.f3)
                time.sleep(1)
            if text_temp0.find('Nada encontrado!') == -1:
                t0 = 'Encontrado'
                escrever = str(r[0]) + '\t' + str(r[1]) + '\t' + str(t0) + '\t' + str(datetime.now()) + '\t' + str(i)
                im0.save('teste2.jpg')
                print(escrever)
                for k in range(10):
                    keyboard.press(Key.esc)
                    time.sleep(0.1)
                keyboard.press(Key.f3)
                time.sleep(1)

            with open('c18_ozols.txt', 'a', encoding='utf-8') as txt:
                txt.write(escrever + '\n')
                txt.close()
