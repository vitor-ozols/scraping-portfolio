import scrapy


class GlSpider(scrapy.Spider):
    name = 'gl'
    allowed_domains = ['google.com']
    start_urls = ['http://google.com/']

    def parse(self, response):
        pass
