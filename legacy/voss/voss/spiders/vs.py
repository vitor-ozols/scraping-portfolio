import scrapy


class VsSpider(scrapy.Spider):
    name = 'vs'
    start_urls = [f'https://rauh-hydraulik.de/search?page={n}&query=voss' for n in range(1, 39)]

    def parse(self, response, **kwargs):
        pass
