from os import environ as _legacy_environ
import scrapy
from fake_useragent import UserAgent

data = r'C:\Users\example-user\PycharmProjects\pythonProject\BuscaEan\BuscaEan\data.txt'
reader = open(data, 'r', encoding="utf8")

################################################### SPIDER #################################################################

class GlSpider(scrapy.Spider):

    name = 'gl'
    start_urls = [f"https://www.google.com/search?q={str(i).replace(' ','+')}" for i in reader]

    def parse(self, response, **kwargs):

        for r in response.xpath('//div[@class="kCrYT"]//a/@href'):
            url = str(r.extract())

            # limpa url para tag kCrYT
            url = url[7:str(url).find('&sa=U&')]

            lista_negra = ['google.com','//webcache.',".pdf",".com.au",'https://www.ebay.com/','www.ebay.co.uk','empresas']

            for rr in lista_negra:

                if str(url).find(str(rr)) > -1:
                    url = ""
                    break
                if str(url) == "#":
                    url = ""
                    break

#################################################### HEADERS #############################################################

            # americanas
            headers_AM = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # amazon
            headers_AMZ = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_2'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # estrela 10
            headers_EST10 = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_3'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # shop time
            headers_SHOPT = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_4'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # submarino
            headers_SUBM = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_5'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # megazine luiza
            headers_MGZL = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_6'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            # mundial sky
            headers_MDSK = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_7'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            headers_CBH = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_8'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            headers_EXT = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_9'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            headers_PTF = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_10'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }

            headers_TELHA = {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Host": _legacy_environ['LEGACY_HOST_11'],
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "User-Agent": str(UserAgent().random)
            }


############################################### CONDICOES ##############################################3

            url = str(url).replace("/search?q=related:","http://")

            if url != "" and url.find('www.amazon.com') > -1:
                yield scrapy.Request(url, callback=self.parseAMZ, headers=headers_AMZ)

            '''
            if url != "" and url.find('www.americanas.com') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parseAM, headers=headers_AM)

            if url != "" and url.find('www.estrela10.com') > -1:
                yield scrapy.Request(url, callback=self.parseEST10, headers=headers_EST10)

            if url != "" and url.find('www.shoptime.com') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parseSHPT, headers=headers_SHOPT)

            if url != "" and url.find('www.submarino.com.br') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parseSUBM, headers=headers_SUBM)

            if url != "" and url.find('www.magazineluiza.com.br') > -1:
                yield scrapy.Request(url, callback=self.parseMGZL, headers=headers_MGZL)

            if url != "" and url.find('mundialsky.com.br') > -1:
                yield scrapy.Request(url, callback=self.parseMDSK, headers=headers_MDSK)

            if url != "" and url.find('casasbahia.com.br') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parseCBH, headers=headers_CBH)

            if url != "" and url.find('extra.com.br') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parseEXT, headers=headers_EXT)

            if url != "" and url.find('pontofrio.com.br') > -1:
                if url.find("%") > -1:
                    url = str(url[0:url.find("%")])
                yield scrapy.Request(url, callback=self.parsePTF, headers=headers_PTF)

            #if url != "" and url.find('telhanorte.com.br') > -1:
            #    yield scrapy.Request(url, callback=self.parseTELHA, headers=headers_TELHA)
'''

################################### AMERICANAS #############################################

    def parseAM(self, response):

        tl = str(response.xpath('//title//text()').get()).replace("nas americanas","")
        ds = str(response.xpath('//*[@id="info-section"]/div//text()').extract()).replace('\n',"<br>")
        ft1 = response.xpath('//div[@class="src__SelectedOption-riozl5-0 bjONSk"]//text()').extract()
        ft2 = response.xpath('//table[@class="src__SpecsCell-sc-70o4ee-6 gAUMqG"]//text()').extract()
        im = response.xpath('//img[@loading="lazy"]//@src').extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### AMAZON #############################################

    def parseAMZ(self, response):

        tl = response.xpath('//meta[@name="keywords"]//@content').get()
        ds = str(response.xpath('//*[@id="productDescription"]/p//text()').extract()).replace('\n',"<br>")
        ft1 = str(response.xpath('//*[@id="productDetails_techSpec_section_1"]//text()').extract()).replace('\n',"<br>").replace('\\n',"")
        ft2 = str(response.xpath('//*[@id="productDetails_detailBullets_sections1"]//text()').extract()).replace('\n',"<br>").replace('\\n',"")

        a = response.text

        p = a[int(a.find('ImageBlockATF')):int(a.find('null}]}'))]
        qq = ""
        im = ""
        while p.find('large') > -1:
            q = p.find('large')
            t = p[q:len(p)]
            qq = t[5 : t.find('.jpg')]
            im = qq + " | " + im
            p = t[t.find('.jpg') + 4 : len(t) - t.find('.jpg')]

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### Estrela 10 #############################################

    def parseEST10(self, response):

        tl = response.xpath('//*[@id="content-wrapper"]/article[1]/div/div[4]/div[1]/div[1]/h1//text()').get()
        ds = str(response.xpath('//*[@id="informations"]/div[2]//text()').extract()).replace('\r',"<br>").replace('\t',"<br>").replace('\n',"<br>").replace('\\t',"").replace('\\r\\n',"").replace('\\xa0',"")
        ft1 = str(response.xpath('//*[@id="informations"]/div[3]/table//text()').extract()).replace('\r\n',"<br>").replace('\\r\\n',"")
        ft2 = ""
        im = response.xpath('//div[@class="wd-product-medias-enlarger  wd-widget wd-widget-js"]//@href').extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### SHOPTIME #############################################

    def parseSHPT(self, response):

        tl = str(response.xpath('//title//text()').get()).replace("no Shoptime","")
        ds = str(response.xpath('//*[@id="info-section"]/div//text()').extract()).replace('\n',"<br>")
        ft1 = ""
        ft2 = ""
        im = response.xpath("//div[@class='image-gallery-slides']//source[@media='(min-width: 1025px)']//@srcset").extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### SUBMARINO #############################################

    def parseSUBM(self, response):

        tl = str(response.xpath('//title//text()').get()).replace("no Submarino.com","")
        ds = str(response.xpath('//*[@id="info-section"]/div[1]/section/div[2]/section/div/div//text()').extract()).replace('\n',"<br>")
        ft1 = str(response.xpath('//*[@id="info-section"]/div[2]/section/div[2]/section/table/tbody//text()').extract()).replace('\n'," | ")
        ft2 = ""
        im = response.xpath("//div[@class='image-gallery-slides']//source[@media='(min-width: 1280px)']//@srcset").extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### MEGAZINE LUIZA #############################################

    def parseMGZL(self, response):

        tl = response.xpath('//h1[@class="header-product__title"]//text()').get()
        ds = str(response.xpath('//*[@id="anchor-description"]/div/text()').extract()).replace('\n',"<br>")
        ft1 = str(response.xpath('//*[@id="anchor-description"]//text()').extract()).replace('\n',"<br>")
        ft2 = ""
        im = response.xpath('//div[@class="carousel-product__item js-carousels-main-item zoomable js-zoom"]//@data-src').extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### MUNDIAL SKY #############################################

    def parseMDSK(self, response):

        tl = str(response.xpath('//*[@id="content-int"]/div[1]//text()').get()).replace('\n'," ")
        ds = str(response.xpath('//table[@class="caracteristicas texteditor"]//text()').extract()).replace('\n',"<br>").replace("\t","")
        ft1 = str(response.xpath('//div[@class="info"]//text()').extract()).replace('\n'," | ").replace('\\t',"").replace('\\n',"")
        ft2 = ""
        im = response.xpath('//img[@class="gal_ft"]//@data-imagezoom').extract()

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### CASAS BAHIA ############################################

    def parseCBH(self, response):

        a = str(response.text)

        tl = a[a.find('"name"')+8:a.find('"description"')-2]
        ds = a[a.find('"description"')+15:a.find('"hasWithdrawAtStore"')-2]
        ft1 = a[a.find('"specGroups')+14:a.find('"brand')-2]
        ft2 = ""

        im = a[a.find('"zoomedImages"')+15:a.find(',"ProductPrice"')]

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### EXTRA ############################################

    def parseEXT(self, response):

        a = str(response.text)

        tl = a[a.find('"name"')+8:a.find('"description"')-2]
        ds = a[a.find('"description"')+15:a.find('"hasWithdrawAtStore"')-2]
        ft1 = a[a.find('"specGroups')+14:a.find('"brand')-2]
        ft2 = ""

        im = a[a.find('"zoomedImages"')+15:a.find(',"ProductPrice"')]

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### PONTO FRIO ############################################

    def parsePTF(self, response):

        a = str(response.text)

        tl = a[a.find('"name"')+8:a.find('"description"')-2]
        ds = a[a.find('"description"')+15:a.find('"hasWithdrawAtStore"')-2]
        ft1 = a[a.find('"specGroups')+14:a.find('"brand')-2]
        ft2 = ""

        im = a[a.find('"zoomedImages"')+15:a.find(',"ProductPrice"')]

        yield {
            'title': ' '.join(str(tl).split()),
            'desc': ' '.join(str(ds).split()),
            'feat1': ' '.join(str(ft1).split()),
            'feat2': ' '.join(str(ft2).split()),
            'images': im,
            'URL': response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }

################################### TELHANORTE #############################################

    '''def parseTELHA(self, response):

        a = str(response.text)
        b = a[a.find('{"skus":"')+9:a.find('","searchTerm"')-14]

        link = 'https://www.telhanorte.com.br/api/catalog_system/pub/products/search/?fq=productId%3A' + b

        yield scrapy.Request(link, self.parseTELHA2)

    def parseTELHA2(self, response):

        tl = str(response.xpath('/html/head/title//text()').extract()).replace(' - Telhanorte',"")
        ds = str(response.xpath('//*[@id="anchor-description"]/div/text()').extract()).replace('\n',"<br>")
        ft1 = str(response.xpath('//*[@id="anchor-description"]//text()').extract()).replace('\n',"<br>")
        ft2 = ""

        i = response.xpath('//div[@class="carousel-product__item js-carousels-main-item zoomable js-zoom"]//@data-src')

        im = ""
        for r in i:
            im = r.extract() + " | " + im

        yield {
            'title':tl,
            'desc':ds,
            'feat1 + desc':ft1,
            'feat2':ft2,
            'images':im,
            'URL':response,
            'referer':str(response.request.headers.get('Referer')).replace("b'https://www.google.com/search?q=","")
        }'''
