import scrapy


class AppSpider(scrapy.Spider):
    name = 'app'
    start_urls = open(r'C:\Users\example-user\PycharmProjects\pythonProject\Sakura\app.txt').read().split('\n')

    def parse(self, response, **kwargs):
        yield {
            'url':response,
            'data':response.text
        }
