import scrapy


class BlSpider(scrapy.Spider):
    name = 'bl'

    start_urls = [f'https://www.blight.com.br/loja/busca.php?loja=683033&palavra_busca=%2A&marca%5B0%5D=BLUMENAU+ILUMINA%C3%87%C3%83O&brands%5B0%5D=BLUMENAU+ILUMINA%C3%87%C3%83O&pg={n}' for n in range(24)]

    def parse(self, response, **kwargs):
        for url in response.xpath('//a[@class="box-image"]//@href'):
            yield scrapy.Request(url.extract(), self.parse2)

    def parse2(self, response):
        name = response.xpath('//h1[@class="product-name"]//text()').get()
        att_names = response.xpath('//table[@class="shop_attributes"]//th//text()')
        att_values = response.xpath('//table[@class="shop_attributes"]//td//text()')
        attributes = ""
        for att_name, att_value in zip(att_names, att_values):
            attributes = attributes + " | " + att_name.extract() + ": " + att_value.extract()
        attributes = attributes[3:]
        images = response.xpath('//span[@class="produto-imagem-miniatura"]//@src').extract()
        yield {
            'name':name,
            'attributes':attributes,
            'images':images,
            'url':response.url
        }
