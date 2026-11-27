import scrapy

data = 'C:\\Users\\example-user\\PycharmProjects\\Scrapping_Tramontina\\tramontina\\links.txt'
reader = open(data, 'r')

class TmDimSpider(scrapy.Spider):

    name = 'tm_dim'
    start_urls = [f"{i}" for i in reader]

    def parse(self, response, **kawargs):

        text = str(response.text)
        n = text.find("skuJson_0")
        o = text.find("var skuJson = skuJson_0")
        data = text[int(n):int(o)]

        yield {
            'data':data
        }
