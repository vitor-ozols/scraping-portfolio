import scrapy

class JcSpider(scrapy.Spider):
    name = 'jc'

    start_urls = [f'http://www.jackwal.com.br/br/produtos/metais/?page={i}' for i in range(1,27)]

    #f'http://www.jackwal.com.br/br/produtos/gas/?page={p}' for p in range(1,30)

    def parse(self, response, **kawarsgs):

        for r in response.xpath('//ul[@class="sm-grid-1 md-grid-3 list"]//a/@href'):

            url = 'http://www.jackwal.com.br/br/' + str(r.extract())

            yield {
                url
            }


            #yield scrapy.Request(url, callback=self.parse2)


    '''def parse2(self, response):

        data = str(response.xpath('//div[@class="content"]//text()').extract()).replace('\r'," | ").replace(": ', '",": ").replace("', '"," | ")
        image = response.xpath('//*[@class="fancybox item"]//@href').extract()

        yield {
            response,
            data,
            image
        }'''
