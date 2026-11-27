import scrapy

class UaSpider(scrapy.Spider):

    name = 'uni'
    start_urls = ['https://www.universalautomotive.com.br/universal','https://www.universalautomotive.com.br/maquinas-do-vidro',
                  'https://www.universalautomotive.com.br/uniflex','https://www.universalautomotive.com.br/palhetasmicro-2',
                  'https://www.universalautomotive.com.br/unick','https://www.universalautomotive.com.br/amortex']

    def parse(self, response, **kwargs):

        next_page = response.xpath('//a[@class="next i-next"]//@href').get()
        for r in response.xpath('//h2[@class="product-name"]//a/@href'):

            url = r.extract()
            yield scrapy.Request(url, callback=self.parsePROD)

        yield scrapy.Request(next_page, callback=self.parsePAG)


    def parsePAG(self, response):

        next_page = response.xpath('//a[@class="next i-next"]//@href').get()
        for r in response.xpath('//h2[@class="product-name"]//a/@href'):

            url = r.extract()
            yield scrapy.Request(url, callback=self.parsePROD)

        yield scrapy.Request(next_page, callback=self.parsePAG)

    def parsePROD(self, response):

        name = response.xpath('//div[@class="product-name"]//h1//text()').extract()
        codigo = response.xpath('//div[@class="attributes"]//text()').extract()
        cod = response.xpath('//p[@class="code"]//text()').extract()
        tabela = ' '.join(str(response.xpath('//table[@id="product-attribute-specs-table"]//text()').extract()).split())
        imagens = response.xpath('//a[@class="cloud-zoom"]/@href').extract()

        yield {
            'response': response,
            'name': name,
            'codigo' : codigo,
            'cod': cod,
            'tabelas': tabela,
            'imagens': imagens,
        }
