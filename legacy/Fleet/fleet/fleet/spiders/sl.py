import scrapy


class SlSpider(scrapy.Spider):
    name = 'sl'
    start_urls = [f'https://www.showlub.com.br/marca/fleetguard.html?pagina={n}' for n in range(1,28)]
    def parse(self, response, **kwargs):
        for url in response.xpath('//div[@class="info-produto"]//@href'):
            yield scrapy.Request(url.extract(), self.parse_prod)
        pass

    def parse_prod(self, response):
        manufacturer = response.xpath('//meta[@itemprop="name"]//@content').get()
        name = response.xpath('//h1//text()').get()
        image = response.xpath('//*[@class="conteiner-imagem"]//img[@itemprop="image"]//@src').get()

        tables = response.xpath('//div[@class="abas-custom"]//table')
        tabelas = ""
        for table in tables:
            atts = table.xpath('//tr')
            attributes = ""
            for att in atts:
                attributes = attributes + str(att.xpath('.//td//text()').extract()).replace("\\r","").replace("\\n","").replace('\\t',"").replace(", ''","").replace("'', ", "")
                pass
            tabelas = tabelas + "\t" + attributes

        yield {
            'manufacturer':manufacturer,
            'name':name,
            'image':image,
            'tables':tabelas
        }
