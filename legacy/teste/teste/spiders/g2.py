import scrapy


class G2Spider(scrapy.Spider):
    name = 'g2'
    allowed_domains = ['google.com']
    start_urls = ['http://google.com/']

    def parse(self, response):
        pass
