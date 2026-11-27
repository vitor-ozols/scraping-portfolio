import scrapy


class GmSpider(scrapy.Spider):
    name = 'gm'

    start_urls = [f'https://gammaferramentas.com.br/page/{i}/?s' for i in range(1, 6)]

    def parse(self, response, **kwargs):

        a = response.xpath('//div[@class="name"]//a/@href')
        for aa in a:

            link = aa.extract()
            yield scrapy.Request(link, self.parse2)

    def parse2(self, response):

        name = str(response.xpath('//h1//text()').get()).replace('\t',"").replace('\n',"")
        desc = response.xpath('//div[@class="col-md-6"]//p//text()').extract()
        espc = str(response.xpath('//*[@id="panel2"]/div/div/div/table/tbody//text()').extract()).replace("\n"," ").replace("\xa0"," ").replace('\\n'," | ").replace('\\xa0'," ").replace("\', \'",": ").replace(' :  | : '," | ")
        det = response.xpath('//tr//text()').extract()
        manual = response.xpath('//p[@class="text-center"]//a/@href').get()
        vid = response.xpath('//iframe/@src').get()
        images = response.xpath('//li[@data-target="#thumbCarousel"]//img/@src').extract()

        yield {
            'name':name,
            'desc':desc,
            'espc':espc,
            'det':det,
            'manual':manual,
            'video':vid,
            'images':images,
            'url':response
        }
