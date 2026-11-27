import scrapy


class WgSpider(scrapy.Spider):
    name = 'wg'

    start_urls = [f'https://www.weg.net/catalog/weg/BR/pt/search/cacher/list?text=*&page=1&layoutMode=&originalQuery=*&isPaginate=true&h=null&userUid=anonymous' for i in range(0, 1050)]

    def parse(self, response, **kawargs):
        pass
