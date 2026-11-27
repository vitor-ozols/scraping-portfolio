from skimage.measure import compare_ssim as ssim
import numpy as np
import os
import csv
# import cv2
from PIL import Image # import PIL.Image
from io import BytesIO
import requests
import time
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import csv


def requests_images(link_image_req, link_pasta_req):
    image_req = [None] * 7
    for ii in range(0, 7):
        if ii != 0:
            time.sleep(0.2)
        try:
            os.remove(link_pasta_req + str('temp') + '\\' + str(ii) + '.jpg')
        except:
            pass
        try:
            req = requests.get(link_image_req[ii])
            foreground = Image.open(BytesIO(req.content))
            foreground.load()
            background = Image.new("RGB", foreground.size, (255, 255, 255))
            try:
                background.paste(foreground, mask=foreground.split()[3])
                background.save(link_pasta_req + str('temp') + '\\' + 'Try.jpg', 'JPEG', quality=100)
            except:
                background.paste(foreground)
                background.save(link_pasta_req + str('temp') + '\\' + 'Except.jpg', 'JPEG', quality=100)
                pass
            background.save(link_pasta_req + str('temp') + '\\' + str(ii) + '.jpg', 'JPEG', quality=100)
            image_req[ii] = Image.open(link_pasta_req + str('temp') + '\\' + str(ii) + '.jpg')
        except:
            image_req[ii] = None
            pass
    return image_req


def resize(image1_resize, image2_resize):
    # Aqui será redimensionado as imagens para mesmo tamanho - Distorcendo a imagem se necessários
    # Caso não queira que distorça, só alterar o método de calculo abaixo
    # Abrindo as imagen
    done_resize = True
    erro_resize = False
    z = 0
    while done_resize:
        try:
            # manipular e deixar as duas imagens do mesmo tamanho e de preferencia, diminuir a maior
            # analisando o tamanho da imagem1
            if image1_resize.size[0] >= image2_resize.size[0]:
                size_x = image2_resize.size[0]
            else:
                size_x = image1_resize.size[0]
            if image1_resize.size[1] >= image2_resize.size[1]:
                size_y = image2_resize.size[1]
            else:
                size_y = image1_resize.size[1]
            size = size_x, size_y
            image1_resize = image1_resize.resize(size)
            image2_resize = image2_resize.resize(size)
            done_resize = False
        except:
            z += 1
            print("Erro request, tentativa: " + str(z))
            time.sleep(2)
            if z >= 10:
                erro_resize = True
                done_resize = False
            pass
    return image1_resize, image2_resize, erro_resize


def mse(imageA, imageB):
    # 'Mean Squared Error' entre as duas imagens é a
    # soma da diferença quadrática entre as duas imagens;
    # Deve analisar duas imagens de mesma dimensão
    err = np.sum((imageA.astype("float") - imageB.astype("float")) ** 2)
    err /= float(imageA.shape[0] * imageA.shape[1])
    return err


def ultimo_i_normal(link_pasta_i, link_csv_i):
    # ultimo_ID = '178910'
    data_i = csv.reader(open(link_pasta_i + link_csv_i, 'r'))
    with open(link_pasta_i + str(r'id.txt'), 'r') as id_txt:
        ultimo_ID = str(id_txt.readlines())
        ultimo_ID = ''.join([t for t in ultimo_ID if t.isdigit()])
    valor_i = None
    j = 0
    while valor_i is None:
        # T = str(data_i['ID'].values[j])
        for linha_i in data_i:
            # id_linha = linha[0]
            if ultimo_ID == str(linha_i[0]):
                print('Último foi o ID: ' + str(linha_i[0]) + ' - i: ' + str(j))
                valor_i = j + 1
                break
            j += 1
    data_i = None
    if valor_i is None:
        valor_i = 0
        print("Não localizado o valor de i")
    return valor_i


def compare_images_normal():
    link_pasta = str(r'F:\Python Felipe\ComparaImagens_v4\Normal') + '\\'
    # link_excel = str(r'Imagens_n.xlsx')
    # data = pd.read_excel(link_pasta + link_excel)
    # qtd_t = data['ID'].size
    # i = 0
    # print('Último foi o ID: ' + str(data['ID'].values[i - 1]))
    link_csv = str('Imagens_n.csv')
    x = ultimo_i_normal(link_pasta, link_csv) # 64421
    linkimage_x = [None] * 7
    image_x = [None] * 7
    i = 0
    open_csv = csv.reader(open(link_pasta + link_csv, 'r'))
    for linha in open_csv:
        if x <= i < 204000: # Não executar para o ultimo
            try:
                # id_image = data['ID'].values[i] # 1013188
                # linkimage = data['Link'].values[i]
                # id_image =str('177806')
                # linkimage = 'https://portal.example.invalid/produtos/full/71/71/interruptor-de-luz-de-freio-1827171-0000000000000.png'
                id_image = linha[0]
                linkimage = linha[1]
                linkimage_x[0] = (linkimage.replace("/full/", "/pp/"))
                linkimage_x[1] = (linkimage.replace("/full/", "/p/"))
                linkimage_x[2] = (linkimage.replace("/full/", "/m/"))
                linkimage_x[3] = (linkimage.replace("/full/", "/g/"))
                linkimage_x[4] = (linkimage.replace("/full/", "/gg/"))
                linkimage_x[5] = linkimage
                try:
                    linkimage_x[6] = linha[2]
                except:
                    linkimage_x[6] = None
                    pass
                image_x = requests_images(linkimage_x, link_pasta)
                m_result = None
                s_result = None
                size = None
                is_erro_resize = True
                x = 0
                while x <= 5:
                    if image_x[x] is not None and image_x[x + 1] is not None:
                        image1 = image_x[x]
                        image2 = image_x[x + 1]
                        if x == 5:
                            size = str(size + str("\";\"") + str(image1.size[0]) + "X" + str(image1.size[1]) + str("\";\"") + str(image2.size[0]) + "X" + str(image2.size[1]))
                        elif x == 0:
                            size = str(image1.size[0]) + "X" + str(image1.size[1])
                        else:
                            size = size + str("\";\"") + str(image1.size[0]) + "X" + str(image1.size[1])
                        image1, image2, is_erro_resize = resize(image1, image2)
                        # imgplot = plt.imshow(image1)
                        # plt.show()
                        # imgplot = plt.imshow(image2)
                        # plt.show()
                    if image_x[x] is not None and image_x[x + 1] is not None and is_erro_resize == False:
                        # image1 = cv2.cvtColor(np.array(image1), cv2.COLOR_BGR2GRAY)
                        # image2 = cv2.cvtColor(np.array(image2), cv2.COLOR_BGR2GRAY)
                        image1 = np.array(image1)
                        image2 = np.array(image2)
                        s_x = round(ssim(image1, image2, multichannel=True), 3)
                        m_x = round(mse(image1, image2), 3)
                        if x > 0:
                            s_result = s_result + str("\";\"") + str(s_x)
                            m_result = m_result + str("\";\"") + str(m_x)
                        else:
                            s_result = str(s_x)
                            m_result = str(m_x)
                    else:
                        if x > 0:
                            m_result = m_result + str("\";\"") + "Erro request"
                            s_result = s_result + str("\";\"") + "Erro request"
                        else:
                            m_result = "Erro request"
                            s_result = "Erro request"
                    x += 1
                with open(link_pasta + str(r'resultados_07-03-2019.txt'), 'a') as txtfile:
                    texto_write = str("\"") + str(linkimage) + str("\";\"") + str(m_result) + str("\";\"") + str(s_result) + str("\";\"") + str(id_image) + str("\";\"") + str(size)  + str("\"")
                    print('Realizado normal, i: ' + str(i) + ' - ID: ' + str(id_image))
                    txtfile.write(texto_write + "\n")
                    txtfile.close()
                with open(link_pasta + str(r'id.txt'), 'w') as txt_id:
                    texto_write = str(id_image)
                    txt_id.write(texto_write)
                    txt_id.close()
                i += 1
            except Exception as e:
                with open(link_pasta + str(r'Erros_07-03-2019.txt'), 'a') as txt_error:
                    texto_write = str('Erro em i = ' + str(i))
                    txt_error.write(texto_write + "\n")
                    txt_error.close()
                # print(e)
                print('Erro em i = ' + str(i))
                i += 1
                pass
        i += 1
# inicio i = 0 em 12:34
