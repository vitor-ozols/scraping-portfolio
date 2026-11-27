import requests, csv, time
from bs4 import BeautifulSoup, SoupStrainer
import httplib2
from datetime import datetime

headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

with open('data.csv', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")
    i = 0
    for r in reader:
        i = i + 1

        if i >= 20000:

            page = requests.get(f"https://www.google.com/search?q=" + str(r[18]).replace(" ","+"))
            soup = BeautifulSoup(page.content, "html.parser")
            links = soup.findAll("a")
            email = ""
            mail = ""

            for link in links:

                link_href = link.get('href')

                if "url?q=" in link_href and not "webcache" in link_href:
                    url = link.get('href').split("?q=")[1].split("&sa=U")[0]
                    if str(url).find('.dados.gov') == -1 and str(url).find('.dnb.com') == -1 and str(url).find('m.extra.com') == -1 and str(url).find('.americanas.com') == -1 and str(url).find('.google.com/') == -1 and str(url).find('.casasbahia.com') == -1 and str(url).find('.pdf') == -1 and str(url).find('.youtube.com') == -1 and str(url).find('.jusbrasil.com.br') == -1 and str(url).find('brasilescola.uol') == -1 and str(url).find('.submarino.com') == -1 and str(url).find('.juntacomercial.') == -1 and str(url).find('.amazon.') == -1 and str(url).find('br.mouser.com') == -1 and str(url).find('abep.org') == -1 and str(url).find('letras.mus') == -1 and str(url).find('klm.com') == -1:
                        try:
                            print(url)
                            #req = requests.get(url, headers=headers, timeout=4).content
                            http = httplib2.Http()
                            status, response = http.request(url, headers=headers)
                            soup2 = BeautifulSoup(response, 'lxml')
                            #soup2 = BeautifulSoup(req, 'lxml')

                            p = str(soup2.find('body'))
                            qq = ""
                            email = ""
                            while p.find('@') > -1:
                                q = p.find('@')
                                qq = p[int(q)-30:int(q)+30]
                                email = qq + " | " + email
                                p = p[int(q)+1]

                            try:
                                email = email.replace("\\t"," ").replace("\\n"," ").replace("\\r"," ").replace("\t"," ").replace("\n"," ").replace("\r"," ").replace('cnpj0@yahoo.com.',"").replace('legacy-user@example.invalid',"").replace("data-p='%.@.null,null,null,null,null,nul","|").replace('swiper@6.0.4',"|").replace('REPLACE_IDENTIFIER@sentry.tracking.public.prod.g', "|")
                                email = email.replace(">", "|").replace("<", "|").replace('mailto:',"|").replace('"',"|").replace("@context", "|").replace(";","|").replace(":","|").replace('popper.js@1.16.0',"|").replace('nome@exemplo.com.',"|").replace('legacy-user@example.invalid',"|").replace('abs@.nsf',"|").replace('usuario=legacy-user@example.invalid&amp',"|").replace("?","|")
                                email = email.replace("(","|").replace(")","|").replace(" ","|").replace("\\","|").replace("@keyframes","|").replace('/', "|").replace("legacy-user@example.invalid?v=0.1.0",'|').replace('legacy-user@example.invalid',"|").replace("&amp","|").replace('usuario=legacy-user@example.invalid&amp',"|").replace('legacy-user@example.invalid',"|").replace('fancybox@3.5.7',"|")
                                email = email.replace('||',"|").replace("legacy-user@example.invalid", "|").replace('@eCycleBr',"|").replace('legacy-user@example.invalid',"|").replace('popper.js@1.16.0', "|").replace('legacy-user@example.invalid',"|").replace('[a-z0-9._%+-]+@[a-z0-9.-]+',"|")
                                email = email.split("|")

                                em1 = ""

                                for em in email:
                                    if str(em).find("@") > -1 and str(em).find(".") > -1 and str(em1).find(em) == -1 and str(em).find('.gov') == -1 and str(em).find(',') == -1 and str(em).find('.png') == -1 and str(em).find('.jpg') == -1 and str(em).find(']') == -1 and str(em).find('[') == -1 and str(em).find('legacy-user@example.invalid') == -1 and str(em).find('legacy-user@example.invalid') == -1:
                                        em1 = em + " | " + em1
                                email = em1

                            except:
                                email = ""

                            #print(url + " | " + email)

                        except:
                            #print('erro')
                            pass

                        if str(mail).find(email) == -1:
                            mail = email + " | " + mail

            escrever = r[18] + " | " + mail

            o = 0
            while str(escrever).find(" |  | ") > -1 or o < 20:
                escrever = str(escrever).replace(" |  | ", " | ")
                o = o + 1

            o = 0
            while str(mail).find(" |  | ") > -1 or o < 20:
                mail = str(mail).replace(" |  | ", " | ")
                o = o + 1

            print("CONTADOR: " + str(i) + " | "  + str(datetime.now()) +" | "+ escrever)

            with open('EMAILS_PORTO_REQUEST.txt', 'a', encoding='utf-8') as txt:
                txt.write(r[0] + '\t' + r[1] + '\t' + r[2] + '\t' + r[3] + '\t' + r[4] + '\t' + r[5] + '\t' + r[6] + '\t' + r[7] + '\t' + r[8] + '\t' + r[9] + '\t' + r[10] + '\t' + r[11] + '\t' + r[12] + '\t' + r[13] + '\t' + r[14] + '\t' + r[15] + '\t' +  r[16] + '\t' + r[17] + '\t' + r[18] + '\t' + r[19] + '\t' + escrever + '\n')
                txt.close()

            with open('EXECUCAO.txt', 'a', encoding='utf-8') as txt:
                txt.write("CONTADOR: " + str(i) + " | "  + str(datetime.now()) + " | " + escrever + '\n')
                txt.close()
