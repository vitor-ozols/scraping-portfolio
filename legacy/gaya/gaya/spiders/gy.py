import scrapy


class GySpider(scrapy.Spider):
    name = 'gy'

    start_urls = [f'https://www.gaya.com.br/search-results/q-*/qc-products/page-{i}' for i in range(1, 9)]

    def parse(self, response, **kawargs):
        for link in response.xpath('//a[@aria-hidden="true"]//@href'):
            yield scrapy.Request(link.extract(), self.parse2)

    def parse2(self, response):

        sku = str(response.xpath('//div[@data-hook="sku"]//text()').get()) + " | "
        name = response.xpath('//h1[@data-hook="product-title"]//text()').get()
        esp = response.xpath('//div[@data-hook="info-section-description"]//text()').extract()
        desc = response.css('div._1FTz3').extract()
        img = response.xpath('//div[@data-hook="main-media-image-wrapper"]//@href').extract()

        for ss in str(response.xpath('//*[@id="wix-warmup-data"]/text()').extract()).split('","'):
            if ss.find("sku") > - 1:
                sku = ss + " | " + sku
        for rr in sku.split(" | "):
            yield {
                "sku":rr,
                "name":name,
                "desc":desc,
                "esp":esp,
                "img":img,
                "url":response
            }


        pass
