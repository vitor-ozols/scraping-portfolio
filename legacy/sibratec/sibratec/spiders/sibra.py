import scrapy


class SibraSpider(scrapy.Spider):
    name = 'sibra'
    start_urls = [f'https://www.sibratec.ind.br/pages/produtos-pesquisa.php?ini={n}&q=' for n in range(0, 2498, 12)]

    def parse(self, response, **kwargs):
        for rl in response.xpath('//a[@class="main-btn quick-view"]//@href'):
            url = 'https://www.sibratec.ind.br/pages/' + rl.extract()
            yield scrapy.Request(url, self.parse_product)

    def parse_product(self, response):
        name = response.xpath('//h3[@class="product-name"]//text()').get()
        code = response.xpath('//div[@class="product-body"]//h4//text()').extract()
        ean = str(response.xpath('/html/body/div[4]/div/div/div/div[2]/div/text()').extract())
        unidade = response.xpath('/html/body/div[4]/div/div/div/div[2]/div/p[1]/text()').get()
        desc = response.xpath('//*[@class="tab-content"]//p[@align="justify"]//text()').get()
        table = str(response.xpath('/html/body/div[4]/div/div/div/div[3]/div/table//text()').extract())
        images = response.xpath('//div[@class="product-view-cross"]//@src').extract()
        pdfs = response.xpath('//td[@class="thumb"]//@href').extract()

        yield {
            'name':name,
            'code':code,
            'ean':ean,
            'unidade':unidade,
            'desc':desc,
            'table':table,
            'images':images,
            'pdfs':pdfs,
            'url':response.url
        }
