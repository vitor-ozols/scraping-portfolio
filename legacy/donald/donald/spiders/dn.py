import scrapy


class DnSpider(scrapy.Spider):
    name = 'dn'

    start_urls = [f'https://shop.donaldson.com/store/pt-br/search?No={n}&Nr=product.language%3APortuguese&st=parts' for n in range(0, 8100, 20)]

    def parse(self, response, **kawargs):
        lista = response.xpath('//div[@class="part-details-search visible-xs"]//a[@class="commonLinkClass donaldson-part-details"]//@href')
        for r in lista:yield scrapy.Request(r.extract(), self.parse2)

    def parse2(self, response):
        code = response.xpath('//div[@class="prodTitle hidden-xs"]//text').get()
        name = response.xpath('//div[@class="col-sm-8"]//div[@class="prodSubTitle hidden-xs"]//text()').get()

        pass
