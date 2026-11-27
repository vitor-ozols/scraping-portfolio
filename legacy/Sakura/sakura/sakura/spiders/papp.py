import scrapy


class PappSpider(scrapy.Spider):
    name = 'papp'

    start_urls = open(r'C:\Users\example-user\PycharmProjects\pythonProject\Sakura\p_app.txt').read().split('\n')

    def parse(self, response, **kwargs):
        yield {
            'url':response,
            'data':response.text
        }
