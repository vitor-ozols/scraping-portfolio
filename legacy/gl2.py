import scrapy


class Gl2Spider(scrapy.Spider):
    name = 'gl2'
    allowed_domains = ['google.com']
    start_urls = ['http://google.com/']

    def parse(self, response):
        pass
