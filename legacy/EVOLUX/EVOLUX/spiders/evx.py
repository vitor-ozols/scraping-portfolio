import scrapy

class EvxSpider(scrapy.Spider):

    name = 'evx'

    l1 = [f'https://www.linhaevolux.com.br/buscapagina?fq=C%3a%2f1%2f&PS=12&sl=ef3fcb99-de72-4251-aa57-71fe5b6e149f&cc=4&sm=0&PageNumber={i}'for i in range(1, 4)]
    l2 = [f'https://www.linhaevolux.com.br/buscapagina?fq=C%3a%2f3%2f&PS=12&sl=ef3fcb99-de72-4251-aa57-71fe5b6e149f&cc=4&sm=0&PageNumber={i}' for i in range(1, 4)]
    l3 = [f'https://www.linhaevolux.com.br/buscapagina?fq=C%3a%2f4%2f&PS=12&sl=ef3fcb99-de72-4251-aa57-71fe5b6e149f&cc=4&sm=0&PageNumber={i}'for i in range(1, 12)]
    l4 = ['https://www.linhaevolux.com.br/buscapagina?fq=C%3a%2f6%2f&PS=12&sl=ef3fcb99-de72-4251-aa57-71fe5b6e149f&cc=4&sm=0&PageNumber=1']
    l5 = ['https://www.linhaevolux.com.br/buscapagina?fq=C%3a%2f63%2f&PS=12&sl=ef3fcb99-de72-4251-aa57-71fe5b6e149f&cc=4&sm=0&PageNumber=1']

    start_urls = l1 + l2 + l3 + l4 + l5


    def parse(self, response, **kwargs):

        for r in response.xpath('//b[@class="product-name"]//a/@href'):

            url = r.extract()
            yield scrapy.Request(url, self.parse2)


    def parse2(self, response):

        code = response.xpath('//div[@class="skuReference"]//text()').get()
        name = response.xpath('//*[@id="product-content"]/div[1]/div[3]/div[1]/h1/div/text()').get()
        desc = response.xpath('//div[@class="productDescription"]//text()').extract()
        att = response.xpath('//div[@id="caracteristicas"]//th//text()').extract()
        value = response.xpath('//div[@id="caracteristicas"]//td//text()').extract()
        img = response.xpath('//a[@id="botaoZoom"]//@zoom').extract()

        espec = ""
        for m,n in zip(att, value):

            espec = m + ": " + n + " | " + espec

        yield {
            'code':code,
            'name':name,
            'desc':desc,
            'espec':espec,
            'img':img,
            'url':response
        }
