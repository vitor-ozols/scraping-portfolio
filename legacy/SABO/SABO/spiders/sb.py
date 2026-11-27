import scrapy
import pandas as pd
from bs4 import BeautifulSoup

class SbSpider(scrapy.Spider):
    name = 'sb'

    start_urls = [f'https://www.sabo.com.br/site-search/?fwp_paged={n}' for n in range(1, 82)]

    def parse(self, response, **kwargs):
        for url in response.xpath('//*[@class="fwpl-col prodlinha-col1"]//a//@href'):
            yield scrapy.Request(url.extract(), callback=self.product)

    def product(self, response):
        code = response.css('.codigodedescricao td:nth-of-type(1)::text').get()
        n_ref = response.css('td[width]::text').extract()
        name = response.css('.codigodedescricao td:nth-of-type(2)::text').get()
        retentor = response.css('.codigodedescricao td:nth-of-type(3)::text').get()
        cabecote = response.css('.codigodedescricao td:nth-of-type(4)::text').get()
        attributes = str(response.xpath('//table[@class="dadostecnicos"]//tr//text()').extract()).replace("', ' ",": ")
        image = response.xpath('//table[@class="dadostecnicos"]//@src').get()

        yield {
            'code':code,
            'n_ref':n_ref,
            'name':name,
            'retentor':retentor,
            'canecote':cabecote,
            'attributes':attributes,
            'image':image,
            'url':response.url
        }
