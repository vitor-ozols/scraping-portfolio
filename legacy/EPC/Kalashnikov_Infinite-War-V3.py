from os import environ as _legacy_environ
import csv, os
import time
import pytesseract
from datetime import datetime
from pynput.keyboard import Key, Controller
from PIL import Image, ImageGrab
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import os, sys

'''9BM963414KB137823 - invalido'''

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
data_in = 'LoteD16.txt'
data_out = 'd16_ozols.txt'

def eraser(data_out):

    readFile = open(data_out)
    lines = readFile.readlines()
    readFile.close()
    w = open(data_out, 'w')
    w.writelines([item for item in lines[:-1]])
    w.close()

def epc_start():

    user = _legacy_environ['LEGACY_USER']
    senha = _legacy_environ['LEGACY_SENHA']

    driver = webdriver.Ie(timeout=0)
    driver.get('http://localhost:9000/EWA-net/Login/trySSO.do')
    time.sleep(5)
    driver.find_element('xpath',
        '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[5]/td[2]/input').send_keys(user)
    time.sleep(0.25)
    driver.find_element('xpath',
        '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[6]/td[2]/input').send_keys(senha)
    time.sleep(0.25)
    driver.find_element('xpath', '//*[@id="content"]/table/tbody/tr[2]/td/form/table/tbody/tr[8]/td/input[1]').click()
    time.sleep(4)
    xpath = '//*[@id="Image88881"]'
    try:
        driver.find_element('xpath', xpath).send_keys(Keys.ENTER)
    except:
        pass
    time.sleep(3)
    try:
        driver.find_element('xpath', '//*[@id="content_container"]/table/tbody/tr/td[3]/table/tbody/tr[4]/td/table/tbody/tr[3]/td/form/input[2]').send_keys(Keys.ENTER)
        time.sleep(3)
        driver.find_element('xpath', xpath).send_keys(Keys.ENTER)
    except:
        pass

    time.sleep(10)

    verify_2 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(0, 0, 255, 255)), lang='eng'))
    a_ = verify_2.find("Arquivo")
    b_ = verify_2.find('Opgées')
    c_ = verify_2.find("Localizar")
    d_ = verify_2.find('Mercedes-Benz')

    while a_ == -1 or b_ == -1 or c_ == -1 or d_ == -1:
        verify_2 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(0, 0, 255, 255)), lang='eng'))
        a_ = verify_2.find("Arquivo")
        b_ = verify_2.find('Opcées')
        c_ = verify_2.find("Localizar")
        d_ = verify_2.find('Mercedes-Benz')
        time.sleep(5)

    from pynput.mouse import Button, Controller

    mouse = Controller()
    mouse.move(-3000, -3000)
    time.sleep(0.5)
    mouse.move(600, 22)
    mouse.click(Button.left)
    time.sleep(0.1)
    mouse.click(Button.left)

    from pynput.keyboard import Key, Controller
    time.sleep(4)
    keyboard = Controller()
    keyboard.press(Key.tab)
    time.sleep(2)
    keyboard.type('9BM958472KB135515')
    time.sleep(2)
    keyboard.press(Key.enter)
    driver.close()
    time.sleep(10)
    keyboard.press(Key.f3)
    time.sleep(5)

if __name__ == "__main__":

    epc_start()

    for ti in range(5):
        time.sleep(1)
        print(ti)

    with open(data_in, 'r', encoding='utf-8', errors='ignore') as lb:
        reader = csv.reader(lb, delimiter="\t")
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
        n = int(open('contador.txt', 'r', encoding="utf8").read())

        for r in reader:

            i = i + 1

            if i >= n:
                open('contador.txt', 'w', encoding="utf8").write(str(i))
                t_ = True

                while t_ == True:

                    try:

                        t_ = False

                        keyboard.type(r[0])
                        time.sleep(0.5)
                        keyboard.press(Key.enter)
                        time.sleep(2)

                        verify_4 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(551, 306, 812, 420)), lang='eng'))
                        va = verify_4.find("Informagéo")
                        vb = verify_4.find("Woeteaurserido")
                        if va > -1 or vb > -1:
                            escrever = str(r[0]) + '\t' + str(r[1]) + '\t' + "Baumuster Inválido" + '\t' + str(datetime.now()) + '\t' + str(i)
                            print(escrever)
                            with open(data_out, 'a', encoding='utf-8') as txt:
                                txt.write(escrever + '\n')
                                txt.close()
                            keyboard.press(Key.enter)
                            time.sleep(2)
                            break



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

                        verify_3 = str(pytesseract.image_to_string(ImageGrab.grab(bbox=(170, 240, 255, 264)), lang='eng'))
                        if verify_3.find('Nimero') == -1:
                            t_ = True
                            raise Exception("ERRO NO NÚMERO: " + str(i) + " | Esta clicando em denominação")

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

                        verify_1 = len(str(pytesseract.image_to_string(ImageGrab.grab(bbox=(190, 50, 370, 70)), lang='eng')))

                        with open(data_out, 'a', encoding='utf-8') as txt:
                            txt.write(escrever + '\n')
                            txt.close()

                        if verify_1 > 1:

                            try:
                                raise Exception(
                                    "ERRO NO NÚMERO: " + str(i) + " | O Input de Chassi já estava preenchido Fechar o programa")
                            except:
                                time.sleep(5)
                                os.system("taskkill /f /im  jp2launcher.exe")
                                print(
                                    "ERRO NO NÚMERO: " + str(i) + " | O Input de Chassi já estava preenchido Fechar o programa")
                                time.sleep(30)
                                epc_start()
                                eraser(data_out)

                                n = int(open('contador.txt', 'r', encoding="utf8").read())
                                i = n - 1
                                m = open('contador.txt', 'w', encoding="utf8").write(str(i))

                                t_ = True
                    except:
                        t = True
                        os.system("taskkill /f /im  jp2launcher.exe")
                        epc_start()
