import csv, datetime, time, os, sys
from selenium import webdriver
from selenium.webdriver.common.keys import Keys


def limpar(Variavel):
    Variavel = str(Variavel).replace("Á","a").replace("á","a").replace("Â","a").replace("À","a").replace("Å","a").replace("Ã","a").replace("È","e").replace("Ë","e").replace("é","e").replace("è","e").replace("ë","e").replace("Í","i").replace("Î","i").replace("Ì","i").replace("í","i").replace("ì","i").replace("î","i").replace("ô","o").replace("Ò","o").replace("Õ","o").replace("Ö","o").replace("ó","o").replace("ò","o").replace("õ","o").replace("Ç","c").replace("Ñ","n").replace("Ý","y").replace("ú","u").replace("ù","u").replace("Ú","u").replace("Ù","u").replace("Ü","u").replace("ü","u")
    return Variavel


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



if __name__ == '__main__':
    desconsiderar_urls = [
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
        'https://produto.mercadolivre.com.br/REPLACE_IDENTIFIER'
    ]
    j = 0
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--headless')
    driver = webdriver.Chrome(options=chrome_options)
    driver.get('https://www.mercadolivre.com.br')
    f = open('lista_link.csv', 'r', encoding='utf-8', errors='ignore')
    total = 0
    for r in csv.reader(f, delimiter="\t"):
        total += 1
    f = open('lista_link.csv', 'r', encoding='utf-8', errors='ignore')
    n = int(open('contador.txt', 'r', encoding="utf8").read())
    for r in csv.reader(f, delimiter="\t"):
        j += 1
        if n <= j <= 109327:
            open('contador.txt', 'w', encoding="utf8").write(str(j))
            try:
                # Limpa a barra de busca, escreve o código do produto, aperta tecla ENTER
                espera(xp='/html/body/header/div/form/input')
                driver.find_element('xpath', '/html/body/header/div/form/input').clear()
                time.sleep(0.1)
                driver.find_element('xpath', '/html/body/header/div/form/input').send_keys(r[2] + ' ' + r[1])
                time.sleep(0.1)
                driver.find_element('xpath', '/html/body/header/div/form/input').send_keys(Keys.ENTER)
                time.sleep(0.8)
                '''
                While para considerar paginação. Se encontrar produto
                varíavel falso recebe True, quebrando o loop do for e do while com a função break
                '''
                falso = False
                while falso == False:
                    '''
                    driver find elmentS no plural pois se trata de um grupo de URLS,
                    O grupo passa pelo for rr in links abrindo url a url.
                    '''
                    '''
                    Se a quantidade de itens da lista de links ser igual a zero, a condição abaixo consierada
                    a outra possilbidade de xpath com as urls
                    '''
                    links = driver.find_elements('xpath', '//a[@class="ui-search-item__group__element ui-search-link"]')
                    if len(links) == 0:
                        links = driver.find_elements('xpath', '//a[@class="ui-search-result__content ui-search-link"]')
                    contador = 0
                    for rr in links:
                        contador = contador + 1
                        # Busca os 15 primeiros links de resultados
                        if contador >= 15:
                            falso = True
                            print("Não localizado - i: " + str(j) + '/Total: ' + str(total) + " - " + str(datetime.datetime.now()))
                            break
                        link = rr.get_attribute('href').split('_JM')[0] + '_JM'
                        if link in desconsiderar_urls or 'https://click1.mercadolivre.com.br/mclics/clicks/external/MLB/count' in link or 'MLB15045353' in link:
                            # Entra aqui quando o link faz parte de uma lista negra
                            # contador = contador - 1
                            continue
                        print(link)
                        # função para abrir nova guia no navegador
                        driver.execute_script("window.open('');")
                        # função para operar a guia nova
                        driver.switch_to.window(driver.window_handles[1])
                        driver.get(str(link))
                        espera(xp='/html/body/header/div/form/input')
                        # função para coletar script html da pagina do produto
                        html_ml = driver.find_element('xpath', 'html').text.replace(' ', '').replace('.', '')
                        # transfor o titulo em minuculo para verificação no if abaixo
                        # tranformar todas variáveis do driver.find_elements em vazias pelo try/except, se não da erro
                        try:
                            nome = str(driver.find_element('xpath', '//h1').text).lower()
                            nome = limpar(nome)
                        except:
                            nome = ""
                            pass
                        '''
                        Xpath by elmentS pois se trata de um grupo de URLS,
                        o for loop concatena as imagens com | seprado por prioridades
                        '''
                        try:
                            imagens = driver.find_elements('xpath', '//img[@class="ui-pdp-image ui-pdp-gallery__figure__image"]')
                            ii = ""
                            for i in imagens:
                                ii = ii + " | " + i.get_attribute('data-zoom')
                            imagens = ii
                        except:
                            imagens = ""
                            pass
                        # xpaths com as informações do produto
                        try:
                            titulo = driver.find_element('xpath', '//h1').text
                        except:
                            titulo = ""
                            pass
                        try:
                            descricao = str(driver.find_element('xpath', '//p[@class="ui-pdp-description__content"]').text).replace('\n',"<br>")
                        except:
                            descricao = ""
                            pass
                        escrever = str(r[0]) + '\t' + str(r[1]) + '\t' + str(r[2]) + '\t' + link + '\t' + titulo + '\t'+ descricao + '\t' + imagens
                        # condições de verificação de produto
                        # if str(html_ml).find(r[1]) > -1 and str(html_ml).find(r[2]) > -1 and nome.find('+') == -1 and nome.find('kit') == -1:
                        if r[1].upper() in html_ml.upper() and r[2].upper() in html_ml.upper():
                            print("Localizado - i: " + str(j) + '/Total: ' + str(total) + " - " + str(datetime.datetime.now()) + ' ' + r[2])
                            # condições para quenrar o while
                            falso = True
                            with open('itens-ml-rodobens-02-08-2021.txt', 'a', encoding="utf-8") as txt:
                                txt.write(escrever + "\n")
                                txt.close()
                            # fecha a guia e volta a guia anterior (pagina de busca)
                            driver.close()
                            driver.switch_to.window(driver.window_handles[0])
                            time.sleep(0.5)
                            break
                        # fecha a guia e volta a guia anterior (pagina de busca)
                        driver.close()
                        driver.switch_to.window(driver.window_handles[0])
                        time.sleep(0.5)

                    # Não pesquisar nas próximas páginas
                    break
                    """
                    # Caso o produto seja encontrado, quebrar o loop
                    if falso == True:
                        break
                    try:
                        # tentar paginação caso o produto não seja encontrado na primeira pagina de busca
                        next_page = driver.find_element_by_xpath('//*[@id="root-app"]/div/div[1]/section/div[3]/ul/li[2]/a/span[1]')
                        # a função abaixo força o navegador a ir até onde o xpath esta localizado
                        webdriver.ActionChains(driver).move_to_element(next_page).click(next_page).perform()
                    except:
                        break
                    """
            except Exception as e:
                exc_type, exc_obj, exc_tb = sys.exc_info()
                fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                print('Erro 1/2: no arquivo: ' + str(fname) + ' - Linha n°' + str(exc_tb.tb_lineno))
                print('Erro 2/2: ' + str(e))
                pass
