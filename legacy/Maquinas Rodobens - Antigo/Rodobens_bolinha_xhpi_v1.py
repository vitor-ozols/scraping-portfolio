from bs4 import BeautifulSoup
from selenium import webdriver
import time, re, csv, os, sys, datetime, random, requests, json, math
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from PIL import Image, ImageDraw
from pathlib import Path
import urllib.request



pasta_arq_img_sem_bolinha = r'C:\Users\example-user\Pictures\Mercedes\Sem Bolinha' + '\\'
pasta_arq_img_com_bolinha = r'C:\Users\example-user\Pictures\Mercedes\Com Bolinha' + '\\'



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


def criar_img_bolinha(left, top, n_b, t_style, url, str_codigo):
    try:
        foreground1 = Image.open(str(r'bolinha5.png'))
        text = '{\"' + t_style[:-1].replace('; ', ', \"').replace(': ', '\": ').replace('%', '') + '}'
        d_style = json.loads(text)
        # 14 é uma constante do tamanho da bolinha - será multiplicado
        background = Image.open(pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
        quadrado_x = d_style['width']*background.size[0]/100
        quadrado_y = d_style['height']*background.size[1]/100
        diametro = math.sqrt(quadrado_x*quadrado_x + quadrado_y*quadrado_y)
        size_bolinha = int(diametro)
        dif_x = int((diametro - quadrado_x)/2)
        dif_y = int((diametro - quadrado_y)/2)
        #size_bolinha = int( max(d_style['width']*background.size[0], d_style['height']*background.size[1]) * 0.011 )
        foreground = foreground1.resize((size_bolinha, size_bolinha))
        list_circle_x = left[3:].split(' | ')
        list_circle_y = top[3:].split(' | ')
        file = pasta_arq_img_com_bolinha + str_codigo[0] + '.jpg'
        final4 = Image.new("RGBA", background.size)
        try:
            final4 = Image.alpha_composite(final4, background)
        except:
            final4.paste(background, (0, 0))
            pass
        final1 = Image.new("RGBA", background.size)
        for rr in range(len(list_circle_x)):
            c_x = int(float(list_circle_x[rr]) - dif_x)
            c_y = int(float(list_circle_y[rr]) - dif_y)
            # background.paste(foreground, (c_x, c_y), mask=foreground)
            final1.paste(foreground, (c_x, c_y))
        final4 = Image.alpha_composite(final4, final1)
        link_save = str(file)
        final4 = png_to_jpg(final4)
        final4.save(link_save, optimize=True, quality=90)
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / codigo: ' + str(str_codigo[0]) + ' - pulará a criação de imagem com bolinha')
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
        pass


if __name__ == '__main__':
    try:
        i = 1
        with open('lista2.csv', "r", encoding="utf-8") as lb:
            reader = csv.reader(lb, delimiter='\t')
            for r in reader:
                if i >= 1:
                    criar_img_bolinha(r[0], r[1], r[2], r[3], r[4], [r[5]]) # (left, top, n_b, t_style, url, str_codigo)
                i += 1
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / codigo: ' + str(r[0]))
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
