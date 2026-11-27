import scrapy

data = r'C:\Users\example-user\PycharmProjects\pythonProject\EVOLUX\links.txt'
reader = open(data, 'r')

class UlrSpider(scrapy.Spider):

    name = 'ulr'

    start_urls = [f"{i}" for i in reader]

    def parse(self, response, **kwargs):

        code = response.xpath('//div[@class="skuReference"]//text()').get()
        name = response.xpath('//*[@id="product-content"]/div[1]/div[3]/div[1]/h1/div/text()').get()
        desc = response.xpath('//div[@class="productDescription"]//text()').extract()
        att = response.xpath('//div[@id="caracteristicas"]//th//text()').extract()
        value = response.xpath('//div[@id="caracteristicas"]//td//text()').extract()
        img = response.xpath('//a[@id="botaoZoom"]//@zoom').extract()

        espec = ""
        for m, n in zip(att, value):
            espec = m + ": " + n + " | " + espec

        yield {
            'code': code,
            'name': name,
            'desc': desc,
            'espec': espec,
            'img': img,
            'url': response
        }
