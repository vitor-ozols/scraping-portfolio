import scrapy, re

codes = open(r'C:\Users\example-user\PycharmProjects\pythonProject\Sakura\codes.txt').read().split('\n')

class SkSpider(scrapy.Spider):
    name = 'sk'

    start_urls = [f'http://sakurafilter.com/products/sak001-{n}' for n in codes]

    def parse(self, response, **kwargs):

        name = re.sub(" +", " ", str(response.xpath('//h1//text()').get()).replace('\n',""))
        data = re.sub(" +"," ", str(response.xpath('//div[@class="bzg bzg--flex"]//text()').extract()).replace('\\n',""))
        img1 = response.xpath('//meta[@property="og:image"]//@content').get()
        images = response.xpath('//div[@class="img-slide__item"]//@src').extract()
        yield {
            'name':name,
            'data':data,
            'img1':img1,
            'images':images,
            'url':response
        }
