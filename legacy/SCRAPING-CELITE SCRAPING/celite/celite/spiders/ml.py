import scrapy

class MlSpider(scrapy.Spider):

    name = 'ml'
    start_urls = [f'https://www.celite.com.br/produtos?qu=&pagina={i}' for i in range(1, 42)]

    def parse(self, response, **kwargs):

        for i in response.css('.views-produtos li > a'):

            link = i.xpath('@href').extract()

            yield from response.follow_all(link, self.parse2)



    def parse2(self, response):

        code = ' '.join(str(response.xpath('//*[@class="code"]//text()').extract()).split()).replace('\\n', "").replace("\\r","")
        name = ' '.join(str(response.xpath('//*[@class="product"]//text()').extract()).split()).replace('\\n', "").replace("\\r","")
        desc = ' '.join(str(response.xpath('//*[@class="descricao"]//text()').extract()).split()).replace('\\n', "").replace("\\r","")
        espc = ' '.join(str(response.xpath('//*[@style="margin-bottom:30px;"]//text()').extract()).split()).replace('\\n', "").replace("\\r","")
        img1 = response.xpath('//*[@id="hash-0"]//img').xpath('@src').extract()
        img2 = response.xpath('//*[@id="hash-1"]//img').xpath('@src').extract()
        img3 = response.xpath('//*[@id="hash-2"]//img').xpath('@src').extract()
        desn = response.xpath('//*[@data-label="Desenho Técnico"]').xpath('@href').get()
        man = response.xpath('//*[@data-label="Manual de Instalação"]').xpath('@href').get()
        video = response.xpath('//*[@class="youtube"]//@href').get()

        yield {
            'url': response,
            'code': code,
            'name': name,
            'desc': desc,
            'espc': espc,
            'img1': img1,
            'img2': img2,
            'img3': img3,
            'desn': desn,
            'man': man,
            'video': video
        }
