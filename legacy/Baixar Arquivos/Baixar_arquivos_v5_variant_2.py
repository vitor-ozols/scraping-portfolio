import urllib.request
from PIL import Image, ImageChops
from io import BytesIO
import requests
import time
import csv
import os
import io
import urllib.request
from pathlib import Path
# import pdf_to_jpg as pj
import urllib.parse


headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/74.0.3729.169 Safari/537.36'}
sendCookie = {}



def trim(im):
    size_x = im.size[0]
    size_y = im.size[1]
    if (size_x * size_y) >= 89478485:
        coef = (89478400/(size_x*size_y))
        new_size_x = int(coef * size_x)
        new_size_y = int(coef * size_y)
        size = new_size_x, new_size_y
        im.thumbnail(size)
        # im.show()
    # bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    # bg.show()
    diff = ImageChops.difference(im, bg)
    diff = ImageChops.add(diff, diff, 2.0, -100)
    temp = diff.getbbox()
    bbox = list(temp)
    # Bordas de 50 pixels
    bbox[0] = bbox[0] - 50 # x inicial
    bbox[1] = bbox[1] - 50 # y inicial
    bbox[2] = bbox[2] + 50 # y final
    bbox[3] = bbox[3] + 50  # x final
    if bbox:
        return im.crop(bbox)


def png_to_jpg(im):
    if im.mode == 'P':
        im = im.convert('RGBA')
        im.palette = None
    im = trim(im)
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bg.paste(im, mask=im)
    # bg = trim(bg)
    return bg


def req(url_req):
    x = 0
    done_req = False
    time.sleep(0.3)
    while done_req == False:
        try:
            try:
                # response = requests.get(url_req, timeout=7) # , headers=headers, cookies=sendCookie, timeout=5)
                response = requests.get(url_req, headers=headers, cookies=sendCookie, timeout=30)
            except:
                print("Timeout" + '\n' + url_req)
                if x >= 2:
                    done_req = True
                x += 1
                time.sleep(0.8)
                continue
            if response.status_code == 200:
                done_req = True
            elif x >= 2:
                done_req = True
            else:
                x += 1
                time.sleep(2.1)
                print('Erro request - tentativa: ' + str(x) + ' - status code: ' + str(response.status_code))
        except Exception as e:
            print('Except ' + url_req)
            print(e)
            continue
    return response


def baixar_arquivos(link_req, pasta_arq_req, name_req):
    try:
        filename = Path(pasta_arq_req + name_req)
        try:
            response_b = req(link_req)
            filename.write_bytes(response_b.content)
        except:
            urllib.request.urlretrieve(link_req, pasta_arq_req + name_req)
            print('Realizado por urllib.request.urlretrieve ' + str(link_req))
            pass
        ee = False
    except Exception as e:
        print(e)
        ee = True
        pass
    return ee


def baixar_imagens_jpg(link_req, pasta_arq_jpg, name_jpg):
    try:
        response_jpg = req(link_req)
        image_req = Image.open(BytesIO(response_jpg.content))
        try:
            if image_req.mode != 'RGB':  # and image_req.mode != 'I':
                #     image_req = image_req.convert('RGB')
                image_req = png_to_jpg(image_req)
            image_req.save(pasta_arq_jpg + name_jpg)
        except:
            urllib.request.urlretrieve(link_req, pasta_arq_jpg + name_jpg)
            print('Realizado por urllib.request.urlretrieve ' + str(link_req) + '\n' + link_req)
            pass
        ee = False
    except Exception as e:
        print(e)
        print('Não realizado/salvo ' + str(link_req) + '\n' + link_req)
        ee = True
        pass
    return ee
X=''


# =CARACT(34)&B2&CARACT(34)&","&CARACT(34)&D2&CARACT(34)
if __name__ == '__main__':
    pasta = os.getcwd() + '\\'
    lista_link = pasta + str(r'Lista_link.csv')
    pasta_arq = str(r'C:\Users\example-user\Desktop\Wurth\Cadastro\DEMANDA NOVA - 2\IMAGENS-ORGANIZADAS') + '\\'
    try:
        with open(lista_link, 'r', encoding='utf-8', errors='ignore') as lb:
            reader = csv.reader(lb, delimiter="\t")
            data = list(reader)
            row_count = len(data)
            reader = csv.reader(lb)
            i = 1
            for r in data:
                # qtd = len(r)
                if i >= 0:
                    link1 = r[0]
                    name = r[1]
                    # erro = baixar_arquivos(link1, pasta_arq, name)
                    erro = baixar_imagens_jpg(link1, pasta_arq, name)
                    if erro == False:
                        print("Ok i:" + str(i) + ' - Total: ' + str(row_count))
                    else:
                        print("Erro i:" + str(i))
                        with open(pasta_arq + str(r'Não_salvo.txt'), 'a') as txtfile:
                            texto_write = str("\"") + str(link1) + str("\",\"") + str(name) + str("\"")
                            txtfile.write(texto_write + "\n")
                            txtfile.close()
                i += 1
    except:
        print("Fudeu")
