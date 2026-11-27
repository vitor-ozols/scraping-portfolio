import scrapy, re


class V1Spider(scrapy.Spider):
    name = 'v1'

    start_urls = open(r'C:\Users\example-user\PycharmProjects\pythonProject\VV\codes.txt').read().split('\n')

    def parse(self, response, **kwargs):
        name = response.xpath('//div[@class="subtitulo"]//h2//text()').get()

        t1_atts = response.xpath('//div[@class="descricao"]//li//h3//text()')
        t1_values = response.xpath('//div[@class="descricao"]//li//p//text()')

        att = ""
        for a, v in zip(t1_atts, t1_values):
            att = att + " | " + a.get() + ": " + v.get()
        att = att[3:]

        t2_atts = " ".join(str(response.xpath('//li[@class="itensEquipamentos"]//text()').extract()).split()).replace('\\n',"").replace("\\t","")
        img = response.xpath('//li[@class="itensGaleria"]//@src').extract()


        yield {
            "name":name,
            "atributos":att,
            "infos":t2_atts,
            'imagens':img,
            'url':response.url
        }






        pass
