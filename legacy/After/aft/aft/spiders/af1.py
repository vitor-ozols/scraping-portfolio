import scrapy


class Af1Spider(scrapy.Spider):
    name = 'af1'

    start_urls = [f'https://buyaftermarketparts.com/catalog/dana-spicer/{n}' for n in range(1, 1433)]

    def parse(self, response, **kwargs):
        for r in response.xpath('//td[@class="table__td"]//a/@href'):
            url = 'https://buyaftermarketparts.com' + r.extract()
            yield scrapy.Request(url, self.parse2)

    def parse2(self, response):

        det = response.xpath('//li[@class="details__info-row"]//text()').extract()
        imgs = response.xpath('//li[@class="gallery__slide"]')
        images = ""
        for i in imgs:
            cor = i.xpath('.//span[@class="gallery__slide-caption"]//text()').get()
            img = i.xpath('.//img[@class="gallery__slide-image"]//@src').get()
            images = images + " | " + str(img) + '[' + str(cor) + "]"

        yield {
            'det':det,
            'images':images,
            'url':response
        }
