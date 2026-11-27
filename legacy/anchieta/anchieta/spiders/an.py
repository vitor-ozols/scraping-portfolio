import scrapy, re

class AnSpider(scrapy.Spider):
    name = 'an'

    start_urls = [f'https://www.anchietapecas.com.br/pesquisa.partial?pg={r}&fc=false' for r in range(1, 394)]

    def parse(self, response, **kawargs):


        for p in response.xpath('//h3[@class="name"]//a/@href'):
            url = "https://www.anchietapecas.com.br" + str(p.get())
            yield scrapy.Request(url, self.parse2)

    def parse2(self, response):

        code = response.xpath('//*[@itemprop="productID"]//text()').get()
        name = response.xpath('//h1[@class="name"]//text()').get()
        image = response.xpath('//*[@itemprop="image"]/@src').extract()
        descr = response.xpath('//*[@id="LongDescription"]/div[2]//text()').extract()
        descr2 = '<br>'.join(descr).replace('\\\\r', '').replace('\\\\n', '').replace('\\\\t', '') \
            .replace('\\r', '').replace('\\n', '').replace('\\t', '')
        medidas = str(response.xpath('//*[@id="Specifications"]/div[2]//text()').extract()).replace("\n","<br>").replace("\r","<br>").replace("\t","<br>")
        descr2 = descr2.replace("\n","<br>").replace("\r","<br>").replace("\t","<br>")


        yield {
            'url': response,
            'code': code,
            'name': name,
            'image': image,
            'descr': descr2,
            'medidas': medidas
        }
