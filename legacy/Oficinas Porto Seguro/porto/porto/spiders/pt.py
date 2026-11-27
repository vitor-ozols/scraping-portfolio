import scrapy

data = 'C:\\Users\\example-user\\PycharmProjects\\pythonProject\\Oficinas Porto Seguro\\data.txt'
reader = open(data, 'r', encoding="utf8")

class PtSpider(scrapy.Spider):

    name = 'pt'
    start_urls = [f"https://www.google.com/search?q={str(i).replace(' ','+')}" for i in reader]

    def parse(self, response, **kwargs):

        for r in response.xpath('//div[@class="kCrYT"]//a/@href'):
            url = str(r.extract())

            # limpa url para tag kCrYT
            url = url[7:str(url).find('&sa=U&')]

            lista_negra = ['google.com','//webcache.',".pdf","escavador.com/diarios/",".pr.gov.br",
                           'wwww.trasparencia.',".ma.gov.br",".dados.gov.br/fornecedores",
                           "www.amazon.com.br",".ba.gov.br",'.facebook.com',"mercadolivre.com",
                           'wikipedia.org','instagram.com','fgv.br','linkedin.com','jusbrasil.com.br',
                           'www.amazon.com','/pdf/','americanas.com','.jus.br','usp.br']

            for rr in lista_negra:

                if str(url).find(str(rr)) > -1:
                    url = ""
                    break
                if str(url) == "#":
                    url = ""
                    break

            url = str(url).replace("/search?q=related:","http://")

            if url != "":
                yield scrapy.Request(url, callback=self.parse2)


    def parse2(self, response):

        texto = response.text

        p = str(texto)
        qq = ""
        email = ""
        while p.find('@') > -1:
            q = p.find('@')
            qq = p[int(q) - 30 : int(q) + 30]
            email = qq + " | " + email
            p = p[int(q) + 1 : len(p)]

        restricoes_texto = [";",":",'\\n','\\t','\\r','\n','\r','\t','&','$','[',']','ç','{','}',")","(",'legacy-user@example.invalid',
                            'legacy-user@example.invalid',"\\","//","/",'"',"'","=","<",">","~","+","!","^","´","`","mailto:",
                            'ionicons@4.5.10-0',"@fontawesome",'legacy-user@example.invalid','popper.js@1.16.0',
                            'legacy-user@example.invalid','@JorgeB.',"@mackenzie.br","@usp.","swiper@6.0.4","legacy-user@example.invalid",
                            'legacy-user@example.invalid',"legacy-user@example.invalid",'legacy-user@example.invalid',"@since 4.2.0",
                            'vanilla-lazyload@8.17.0'," @ ",'legacy-user@example.invalid'," instagram ","legacy-user@example.invalid",
                            "?",'axios@0.19.0','frontend-js-spa-web@2.0.15','legacy-user@example.invalid','@sentry-logs.',
                            'legacy-user@example.invalid','legacy-user@example.invalid','legacy-user@example.invalid','legacy-user@example.invalid','slick-carousel@1.8.1',
                            "legacy-user@example.invalid",'@version 0.9.0','js-cookie@2.2.0',"@keydown.tab","leaflet@1.5.1","@sentry.wixpress.com",
                            'legacy-user@example.invalid','@.','lodash@4.17.15','focus-within-polyfill@5.0.9','core-js-bundle@3.2.1',
                            ' - ','legacy-user@example.invalid','user.options@1hzgi','legacy-user@example.invalid','fapesp.br','legacy-user@example.invalid',
                            'legacy-user@example.invalid','legacy-user@example.invalid',"@bp.org.br",'@tjam.jus.br','autocomplete.js@0.2',
                            'd3@3.5.6','user.options@1hzgi','user.options@1hzgi','slick-carousel@1.8.1','select2@4.0.12',
                            '. ','@sentry.publons.com',"cyclical-json@2.1.3",'@@@','@@','@jingle.bus','legacy-user@example.invalid',
                            '..','@ViewBag.','@version 192.0.2.1','@sentry.glassdoor.com','legacy-user@example.invalid','@guiafacil.com',
                            'leaflet@1.3.1','popper.js@1.16.1',"leaflet@1.7.1",'legacy-user@example.invalid',"t.@9",".@EHo","6oiE9.@wW",
                            "A.@E9lB","MlW6.@wwl9qW","t.@H6Wwl","MlW6.@E","lKoEl.@9","AoEl.@9",".@9","oZ.@wwl9qW","96WN.@wW",".@wW",
                            "lE9.@ESl",".@wwl9qW",'@document.onl','legacy-user@example.invalid'," ",'@domain.com','l.@','.@ESl'
                            ]

        for e in restricoes_texto:
            email = str(email).replace(str(e),"|")

        email = email.split("|")

        em1 = ""
        for em in email:
            if str(em).find("@") > -1 and str(em).find(".") > -1 and str(em1).find(em) == -1 and str(em).find(
                    '.gov') == -1 and str(em).find(',') == -1 and str(em).find('.png') == -1 and str(em).find(
                    '.jpg') == -1 and str(em).find('vtex') == -1:

                em1 = em + " | " + em1

        email = em1

        if email != '':

            yield {
                'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","").replace("+"," "),
                'site':response,
                'email':email
            }
