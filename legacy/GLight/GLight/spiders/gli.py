import scrapy


class GliSpider(scrapy.Spider):
    name = 'gli'

    start_urls = ['http://b2b.glight.com.br/']

    def parse(self, response, **kwargs):

        pass
