from os import environ as _legacy_environ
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


# Baixar o chrome selenium da versão do Google Crome do seu PC
delay = 25
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}
nome_csv_codigos = 'lista.csv'
nome_arquivo_resultado = 'resultado_lista_sem_imagem_tecnica-25-11-2021.txt'
pasta_arq_img_sem_bolinha = os.getcwd() + r'\Sem Bolinha' + '\\'
pasta_arq_img_com_bolinha = os.getcwd() +  r'\Com Bolinha\resultado_lista_sem_imagem_tecnica-25-11-2021' + '\\'

xpaths = {
    'xpath_fechar_busca': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/button',
    'xpath_campo_chassi': '//*[@id="identtext"]',
    'xpath_campo_codigo': '//*[@id="partnumber"]',
    'xpath_botao_pesquisar': '/html/body/app-root/app-ident-input/div/div/form/div/div[3]/button',
    'xpath_resultado': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/span',
    'xpath_chassi_nao_localizado': '/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div[1]/p',
    'xpath_sessao_expirada': '/html/body/ngb-modal-window/div/div/app-confirm-dialog/div[2]/button',
    'xpath_todas_categorias_1': '/html/body/app-root/app-inquiry-main/div[2]/div[1]/div[2]/div[1]/app-aggselection/nav/div/ul/li',
    'xpath_todas_categorias_2': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[1]/app-kg-selection/div/ul[2]/li',
    'xpath_todas_categorias_3_1': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[2]/div[2]/div/app-tuselection/div/div[2]/ul/li',
    'xpath_todas_categorias_3_2': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div[2]/div[2]/div/app-tuselection/div/div[2]/ul/li/ul/li',
    'xpath_image': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[3]/app-image-panel/div/div[1]/div[1]/div/div[1]/img',
    'xpath_fechar_cookies': '/html/body/div[1]/div[6]/div/div/div[3]',
    'xpath_verificar_carregamento_tabela_1': '/html/body/ngb-modal-window/div/div/app-search-without-context-result-dialog',
    'xpath_linhas_tabela_1': '/html/body/ngb-modal-window/div/div/app-search-without-context-result-dialog/div[1]/div/div[2]/div/table/tbody/tr',
    'xpath_verificar_carregamento_tabela_2': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog',
    'xpath_linhas_tabela_2': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/div[1]/app-fastsearch-result/div/div/div/table/tbody/tr',
    'xpath_fechar_caixa_2': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/app-dialog-header/div/button/i',
    'xpath_sem_resultado_2': '/html/body/ngb-modal-window/div/div/app-search-with-context-result-dialog/app-dialog-header/div/span',
    'xpath_img_tec': '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[3]/app-image-panel/div/div[1]/div[1]/div/div[1]/img'
}


def espera(xp, t_max=20):
    c = 0
    while True:
        if c >= t_max:
            driver.refresh()
            break
        try:
            time.sleep(0.2)
            t = driver.find_element('xpath', xp)
            time.sleep(0.2)
            break
        except:
            time.sleep(0.8)
            c += 1
            pass


def iniciar():
    done_i = False
    multiplicador_time = 2
    while done_i == False:
        try:
            driver.get('https://www.google.com.br/')
            driver.maximize_window()
            time.sleep(2*multiplicador_time)
            driver.get('https://portal.example.invalid/home/')
            time.sleep(2*multiplicador_time)
            # Aceitar cookies - tentativa 1
            try:
                driver.find_element(By.XPATH, '/html/body/div[2]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
                time.sleep(2*multiplicador_time)
            except:
                pass
            # Aceitar cookies - tentativa 1
            try:
                driver.find_element(By.XPATH, '/html/body/div[3]/div[3]/div/div[2]/div/div/div[2]/div[1]/button[2]').click()
                time.sleep(2*multiplicador_time)
            except:
                pass
            try:
                driver.find_element('xpath', '/html/body/div/div[1]/button').click()
                time.sleep(2*multiplicador_time)
            except:
                time.sleep(3*multiplicador_time)
                continue
                #pass
            try:
                driver.find_element('xpath', '//*[@id="userid"]').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT'])
                time.sleep(1*multiplicador_time)
                driver.find_element('xpath', '//*[@id="next-btn"]').click()
                time.sleep(2*multiplicador_time)
            except:
                pass
            try:
                driver.find_element('xpath', '/html/body/div[1]/main/div/div[1]/div/div/div[1]/form/div[2]/div[1]/div/input').send_keys(_legacy_environ['LEGACY_BROWSER_INPUT_2'])
                time.sleep(1 * multiplicador_time)
            except:
                pass
            try:
                driver.find_element('xpath', '/html/body/div[1]/main/div/div[1]/div/div/div[1]/form/div[2]/div[1]/button').click()
                time.sleep(3 * multiplicador_time)
            except:
                pass
            try:
                # Tentará abrir página do buscado -> novo método
                driver.get('https://portal.example.invalid/xhpi/')
                time.sleep(5*multiplicador_time)
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/div/app-tiles/div[2]/div[1]/app-tile').click()
            except:
                # driver.find_element_by_xpath('/html/body/app-root/div/div/div[1]/app-tiles/div[2]/div[1]/app-tile').click()
                pass
            try:
                driver.find_element('xpath', xpaths['xpath_fechar_cookies']).click()
            except:
                pass
            try: # tentar fechar aviso de linguagem
                driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
            except:
                pass
            temp = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))
            done_i = True
        except Exception as e:
            multiplicador_time += 1
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: Erro em "Iniciar/logar" - Aumentaremos o time sleep ' + str(datetime.datetime.now()))
            pass


def forced_go_pg_search():
    done_i = False
    tentativa_pg = 0
    while done_i == False:
        tentativa_pg += 1
        # Tenta abrir a página de pesquisa
        try:
            driver.get('https://portal.example.invalid/xhpi/')
            time.sleep(4*tentativa_pg)
            temp = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_chassi'])))
            done_i = True
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
            print('Erro 2/2: erro página pesquisa, tentará re-logar (iniciar) ' + str(datetime.datetime.now()))
            # No caso de erro -> forçar a ida a página de pesquisa
            iniciar()
            pass


def get_data_of_code(data, str_codigo):
    try:
        t = 0

        # Pagina da vista explodida
        data['url_xentry'] = driver.current_url
        # Verifica se a imagem tecnica carregou
        espera(xp=xpaths['xpath_img_tec'], t_max=10)
        data['url_img_tec'] = driver.find_element(By.XPATH, xpaths['xpath_img_tec']).get_attribute('src')
        baixar_img_tec(data['url_img_tec'])
        data['c_left'] = ''
        data['c_top'] = ''
        data['c_n_b'] = ''
        data['style'] = ''
        for bolinha in driver.find_elements(By.CSS_SELECTOR, '\span[class="callout selected-callout"'):
            data['c_left'] = data['c_left'] + ' | ' + bolinha.get_attribute('data-left')
            data['c_top'] = data['c_top'] + ' | ' + bolinha.get_attribute('data-top')
            data['c_n_b'] = data['c_n_b'] + ' | ' + bolinha.get_attribute('data-calloutid')
            data['style'] = data['style'] + ' | ' + bolinha.get_attribute('style')
        data['arquivo_img_bolinha'] = pasta_arq_img_com_bolinha + str_codigo[0] + '.jpg'
        criar_img_bolinha(data['c_left'], data['c_top'], data['c_n_b'], data['style'], data['url_img_tec'], str_codigo)
        data['categorias'] = ''
        for categoria in driver.find_elements(By.CSS_SELECTOR, '\li[class="breadcrumb-item ng-star-inserted"'):
            data['categorias'] = data['categorias'] + ' > ' + categoria.text.strip()
        data['titulo_2'] = ''
        for categoria in driver.find_elements(By.CSS_SELECTOR, '\li[class="ng-star-inserted"]'):
            data['titulo_2'] = data['titulo_2'] + ' | '
            for c2 in categoria.find_elements(By.TAG_NAME, 'span'):
                data['titulo_2'] = data['titulo_2'] + c2.text
        data['texto_caixa_esq'] = ''
        for caixa_esq in driver.find_elements(By.CSS_SELECTOR, '\li[class="list-group-item p-4 parts-list-item active ng-star-inserted"]'):
            t += 1
            data['texto_caixa_esq'] = caixa_esq.text.replace('\n', ' | ')
            # Escreve um resultado para cada caixinha a esquerda
            if not (os.path.isfile(nome_arquivo_resultado)):
                with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                    text_write = (str('\t'.join(list(data.keys()))))
                    txt.write(text_write + '\n')
                    txt.close()
            with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                txt.write(str('\t'.join(list(data.values()))) + '\n')
                txt.close()

        if t == 0:
            data['texto_caixa_esq'] = 'Nada localizado'
            # Escreve um resultado para cada caixinha a esquerda
            if not (os.path.isfile(nome_arquivo_resultado)):
                with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                    text_write = (str('\t'.join(list(data.keys()))))
                    txt.write(text_write + '\n')
                    txt.close()
            with open(nome_arquivo_resultado, 'a', encoding='utf-8') as txt:
                txt.write(str('\t'.join(list(data.values()))) + '\n')
                txt.close()

    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
        print('Erro 2/2: erro dentro da página de vista exlodida, irá para próxima tentativa nesse código ' + str(datetime.datetime.now()) + 'Erro ' + str(e))
        # No caso de erro -> forçar a ida a página de pesquisa
        # iniciar()
        pass



def get_image_and_data_of_code(str_codigo, qual_selecionar):
    try: #
        try: # Verificar se aparece a msg de erro "O número da peça..."
            if 'número' in driver.find_element('xpath', '/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div/p').text:
                driver.get('https://portal.example.invalid/xhpi/')
                time.sleep(2)
        except:
            pass
        try:  # tentar fechar aviso de linguagem
            driver.find_element('xpath', '/html/body/div[1]/div[6]/div/div/div[3]').click()
        except:
            pass
        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_campo_codigo'])))
        driver.find_element(By.XPATH, xpaths['xpath_campo_chassi']).clear()
        time.sleep(0.4)
        driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).clear()
        time.sleep(0.4)
        driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).send_keys(str_codigo[0])
        time.sleep(0.4)
        driver.find_element(By.XPATH, xpaths['xpath_botao_pesquisar']).click()
        temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_verificar_carregamento_tabela_1'])))
        time.sleep(0.2)
        qtd_itens_caixa_1 = len(driver.find_elements(By.XPATH, xpaths['xpath_linhas_tabela_1']))
        data = {}
        data['codigo pesquisado'] = str(str_codigo[0])
        contador = 0
        for i_caixa_1 in range(qtd_itens_caixa_1):
            item_1 = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_1'] + '[' + str(i_caixa_1 + 1) + ']')
            data['modelo_1'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_1'] + '[' + str(i_caixa_1 + 1) + ']/td[1]').text.replace('\n', '')
            data['peca_1'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_1'] + '[' + str(i_caixa_1 + 1) + ']/td[2]').text.replace('\n', '')
            data['grupo_1'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_1'] + '[' + str(i_caixa_1 + 1) + ']/td[3]').text.replace('\n', '')
            driver.execute_script('document.querySelector("body > ngb-modal-window > div > div > app-search-without-context-result-dialog > div.modal-body.pt-0").scrollTop=' + str(130 + 40 * i_caixa_1))
            item_1.click()
            temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_verificar_carregamento_tabela_2'])))
            # Verificando se a tabela 2 está sem resultados
            if 'Busca - 0 Resultado da busca' in driver.find_element(By.XPATH, xpaths['xpath_sem_resultado_2']).text:
                driver.find_element(By.XPATH, xpaths['xpath_verificar_carregamento_tabela_2']).click()
                time.sleep(0.2)
                driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).clear()
                time.sleep(0.2)
                driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).send_keys(str_codigo[0])
                time.sleep(0.2)
                driver.find_element(By.XPATH, xpaths['xpath_botao_pesquisar']).click()
                temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_verificar_carregamento_tabela_1'])))
                continue
            time.sleep(0.2)
            qtd_itens_caixa_2 = len(driver.find_elements(By.XPATH, xpaths['xpath_linhas_tabela_2']))
            for i_caixa_2 in range(qtd_itens_caixa_2):
                item_2 = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']')
                data['modelo_2'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']/td[1]').text.replace('\n', '')
                data['catalogo_2'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']/td[2]').text.replace('\n', '')
                data['peca_2'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']/td[3]').text.replace('\n', '')
                data['grupo_2'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']/td[4]').text.replace('\n', '')
                data['relevancia_2'] = driver.find_element(By.XPATH, xpaths['xpath_linhas_tabela_2'] + '[' + str(i_caixa_2 + 1) + ']/td[5]').text.replace('\n', '')

                contador += 1
                if qual_selecionar == contador:
                    item_2.click()
                    time.sleep(random.randint(3, 9))
                    """
                    # Analisa se deu msg de erro
                    try:
                        t_temp = 'O número da peça selecionado não é válido para o FIN inserido. Se houver um número da peça disponível para a posição da peça, ele está marcado na lista de peças. Se também não tiver sido possível determinar um número da peça válido para o número da posição, solicitamos que você pesquise a peça necessária manualmente.'
                        if t_temp in driver.find_element_by_xpath('/html/body/app-root/app-notification-stack/div/app-notification-panel/div/div/p').text:
                            qual_selecionar += 1
                            #return False, qual_selecionar
                    except:
                        pass
                    """
                    # verifica se carregou a tabela
                    xpath = '/html/body/app-root/app-inquiry-main/div[2]/div[2]/div/div[1]/div[2]/app-parts-list/div'
                    espera(xp=xpath)
                    get_data_of_code(data, str_codigo)
                    return True, qual_selecionar
                else:
                    continue
            driver.find_element(By.XPATH, xpaths['xpath_fechar_caixa_2']).click()
            time.sleep(0.2)
            driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).clear()
            time.sleep(0.2)
            driver.find_element(By.XPATH, xpaths['xpath_campo_codigo']).send_keys(str_codigo[0])
            time.sleep(0.2)
            driver.find_element(By.XPATH, xpaths['xpath_botao_pesquisar']).click()
            temp = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpaths['xpath_verificar_carregamento_tabela_1'])))
        return True, qual_selecionar
    except Exception as e:
        exc_type, exc_obj, exc_tb = sys.exc_info()
        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_codigo[0]) + ' - Tentará ir para forced_go_pg_search e re-iniciará a pesquisa')
        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
        forced_go_pg_search()
        return False, qual_selecionar


def baixar_img_tec(url):
    # baixar imagem técnica
    try:
        #name_req = url.split('/')[-1] + '.png'
        cookies = driver.get_cookies()
        # s = requests.Session()
        SendCookies = {}
        for cookie in cookies:
            SendCookies[cookie['name']] = cookie['value']
        filename = Path(pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
        try:
            response = requests.get(url, headers=headers, cookies=SendCookies)
            filename.write_bytes(response.content)
        except:
            urllib.request.urlretrieve(url, pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
            # print('Realizado por urllib.request.urlretrieve ' + str(data['linkimage']))
            pass
    except:
        pass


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
    if left == '':
        return
    try:
        foreground1 = Image.open(str(r'bolinha5.png'))
        text = '{\"' + t_style[:-1].replace('; ', ', \"').replace(': ', '\": ').replace('%', '') + '}'
        d_style = json.loads(text)
        # 14 é uma constante do tamanho da bolinha - será multiplicado
        background = Image.open(pasta_arq_img_sem_bolinha + url.split('/')[-1] + '.png')
        quadrado_x = d_style['width'] * background.size[0] / 100
        quadrado_y = d_style['height'] * background.size[1] / 100
        diametro = math.sqrt(quadrado_x * quadrado_x + quadrado_y * quadrado_y)
        size_bolinha = int(diametro)
        dif_x = int((diametro - quadrado_x) / 2)
        dif_y = int((diametro - quadrado_y) / 2)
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


def pausas_aleatorias_e_horario_comercial(contador, limite_banheiro_f):
    contador = contador + 1
    while True:
        # Verifica pausa de banheiro a cada xxx consultas
        if datetime.date.today().isoweekday() == 6:
            if datetime.datetime.strptime("07:30:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("11:50:00", "%X").time():
                break
        if datetime.date.today().isoweekday() == 7:
            # Pausa aleatória entre 10 e 20 minutos
            time.sleep(random.randint(10 * 60, 20 * 60))
            continue
        if contador % limite_banheiro_f == 0:
            t_s = random.randint(6 * 60, 12 * 60)
            print("Pausa de banheiro de " + str(int(t_s / 60)) + ' minutos - Após ' + str(limite_banheiro_f) + ' consultas')
            time.sleep(t_s)
            limite_banheiro_f = random.randint(80, 120)
            contador = 1
            print("Novo limite banheiro é de " + str(limite_banheiro_f) + ' consultas')
        # Verifica horário comercial
        if datetime.datetime.strptime("07:20:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("11:50:00", "%X").time():
            break
        # Pausa para almoço -> 55 a 70 minutos
        elif datetime.datetime.strptime("11:50:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("12:30:00", "%X").time():
            t_s = random.randint(55 * 60, 70 * 60)
            print("Pausa de almoço de " + str(int(t_s / 60)) + ' minutos')
            time.sleep(t_s)
            break
        elif datetime.datetime.strptime("12:30:00", "%X").time() <= datetime.datetime.now().time() < datetime.datetime.strptime("20:50:00", "%X").time():
            break
        else:
            # Pausa aleatória entre 10 e 20 minutos
            time.sleep(random.randint(8 * 60, 15 * 60))
    return contador, limite_banheiro_f


# A9017403605 s
if __name__ == '__main__':
    driver = webdriver.Chrome(options=options)
    i = 1
    contador_banheiro = 1
    limite_banheiro = random.randint(90, 130)
    contador_banheiro, limite_banheiro = pausas_aleatorias_e_horario_comercial(contador_banheiro, limite_banheiro)
    print("Limite banheiro é de " + str(limite_banheiro) + ' consultas')
    with open(nome_csv_codigos, "r", encoding="utf-8") as lb:
        reader = csv.reader(lb)
        print('Inicio em ' + str(datetime.datetime.now()))
        iniciar()
        n = int(open('contador.txt', 'r', encoding="utf8").read())
        for str_codigo in reader:
            i += 1
            if i >= n:
                open('contador.txt', 'w', encoding="utf8").write(str(i))
                contador_banheiro, limite_banheiro = pausas_aleatorias_e_horario_comercial(contador_banheiro, limite_banheiro)
                qual_selecionar = 1
                old_qual_selecionar = 1
                done = False
                tentativa = 0
                while done == False:
                    tentativa += 1
                    print('Realizando i: ' + str(i) +' / Tent.: ' + str(tentativa) +' / Qual_tentar.: ' + str(qual_selecionar) + ' / código: ' + str(str_codigo[0]) + ' - ' + str(datetime.datetime.now()))
                    try:
                        time.sleep(random.randint(1, 10))
                        done, qual_selecionar = get_image_and_data_of_code(str_codigo, qual_selecionar)
                        #time.sleep(random.randint(2, 11))
                        # Voltará para página inicial - página de pesquisa
                        try:
                            driver.find_element('xpath', '/html/body/app-root/div/app-nav-sidebar/app-sidebar/div/div[2]/app-sidebar-button[1]/div').click()
                        except:
                            time.sleep(random.randint(1, 4))
                            driver.get('https://portal.example.invalid/xhpi/')
                            pass
                        if old_qual_selecionar != qual_selecionar:
                            tentativa -= 1
                        old_qual_selecionar = int(qual_selecionar)
                    except Exception as e:
                        exc_type, exc_obj, exc_tb = sys.exc_info()
                        fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                        print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno) + ' / chassi: ' + str(str_codigo[0]))
                        print('Erro 2/2: ' + str(e).replace('\n', ' ').replace('\r', ' '))
                    if tentativa >= 4:
                        done = True

    driver.close()
