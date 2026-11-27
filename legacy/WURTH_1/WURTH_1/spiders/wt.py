import scrapy


class WtSpider(scrapy.Spider):
    name = 'wt'

    start_urls = [f'https://www.wurthonline.com.br/busca?q=&indisponivel=sim&pagina={i}' for i in range(1, 188)]

    def parse(self, response):

        o = response.xpath('//div[@class="y-image"]//a/@href')

        for i in o:
            url = i.extract()
            yield{'url':url}
