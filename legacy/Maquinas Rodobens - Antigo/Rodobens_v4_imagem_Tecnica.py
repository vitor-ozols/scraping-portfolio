import time
import urllib
import sys
import os, datetime
import json
from PIL import Image, ImageDraw
import requests
from io import BytesIO
import csv



link_txt_erros = 'Erros_09-09-2020.txt'
pasta = os.getcwd() + '\\'
pasta_salvar = r'C:\Users\example-user\Desktop\imagens_Rodobens_bolinha\2020-09-29_v2' + '\\'
pasta_imagens_sem_bolinha = r'C:\Users\example-user\Desktop\Imagens_Rodobens'

headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
sendCookie = {}


def png_to_jpg(im):
    if im.mode == 'L':
        im = im.convert('RGB')
    if im.mode == 'P':
        im = im.convert('RGBA')
        im.palette = None
    bg = Image.new("RGB", im.size, (255, 255, 255))
    try:
        bg.paste(im, mask=im)
    except:
        bg.paste(im)
        pass
    return bg


def req(url_req):
    x = 0
    done_req = False
    time.sleep(0.1)
    while done_req == False:
        try:
            response = requests.get(url_req, headers=headers, cookies=sendCookie, timeout=15)
        except:
            print("Timeout")
            time.sleep(0.8)
            if x >= 3:
                done_req = True
            x += 1
            continue
        if response.status_code == 200:
            done_req = True
        elif x >= 3:
            done_req = True
        else:
            x += 1
            time.sleep(1)
            print('Erro request - tentativa: ' + str(x) + ' - status code: ' + str(response.status_code))
    return response


def circle():
    lista_link = pasta + str(r'lista_links.csv')
    link_bolinha_130x130 = pasta + str(r'bolinha5.png')
    foreground1 = Image.open(link_bolinha_130x130)
    # foreground = foreground1.resize((int(30), int(30)))
    try:
        with open(lista_link, 'r', encoding='utf-8', errors='ignore') as lb:
            reader = csv.reader(lb, delimiter="\t")
            row_count = len(list(reader))
            lb.close()
        with open(lista_link, 'r', encoding='utf-8', errors='ignore') as lb:
            reader = csv.reader(lb, delimiter="\t")
            i = 0
            link_im_t = ''
            for r in reader:
                if i >= 0:
                    try:
                        size_bolinha = int(int(r[4])*1.9)
                        foreground = foreground1.resize((size_bolinha, size_bolinha))
                        # if link_im_t != r[0]:
                        #     link_im_t = r[0]
                        #     response = req(link_im_t)
                        # background = Image.open(BytesIO(response.content))
                        # background = background.convert('RGB')
                        file_image = r[0].replace('https://portal.example.invalid/iPartsWebservice/parts/media/', pasta_imagens_sem_bolinha + '\\') + '.png'
                        background = Image.open(file_image)
                        list_circle_x = str(r[1]).split(' | ')
                        list_circle_y = str(r[2]).split(' | ')
                        file = r[3]

                        final4 = Image.new("RGBA", background.size)
                        try:
                            final4 = Image.alpha_composite(final4, background)
                        except:
                            final4.paste(background, (0, 0))
                            pass
                        final1 = Image.new("RGBA", background.size)

                        for rr in range(len(list_circle_x)):
                            c_x = int(float(list_circle_x[rr]) - size_bolinha/2)
                            c_y = int(float(list_circle_y[rr]) - size_bolinha/2)
                            # background.paste(foreground, (c_x, c_y), mask=foreground)

                            final1.paste(foreground, (c_x, c_y))
                        final4 = Image.alpha_composite(final4, final1)

                        link_save = str(pasta_salvar + file)
                        # background = png_to_jpg(background)
                        # background.save(link_save, optimize=True, quality=90)

                        final4 = png_to_jpg(final4)
                        final4.save(link_save, optimize=True, quality=90)

                        print('Feito - i: ' + str(i) + ' / Total:  ' + str(row_count) + ' - ' + str(datetime.datetime.now()))

                    except Exception as e:
                        print('Erro - salvo no txt' + str(datetime.datetime.now()))
                        print(e)
                        with open(link_txt_erros, 'a', encoding='utf-8') as txt:
                            text_write = '\t'.join(r)
                            txt.write('Erro' + '\t' + text_write + '\n')
                            txt.close()
                        pass
                i += 1

    except Exception as e:
        print(e)
        print("Fudeu")


# função 1
if __name__ == '__main__':
    circle()
