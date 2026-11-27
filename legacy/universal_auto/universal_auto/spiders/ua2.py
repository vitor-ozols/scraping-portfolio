import scrapy


class Ua2Spider(scrapy.Spider):
    name = 'ua2'
    allowed_domains = ['universalautomotive.com.br']
    start_urls = ['http://universalautomotive.com.br/']

    def parse(self, response):
        pass
