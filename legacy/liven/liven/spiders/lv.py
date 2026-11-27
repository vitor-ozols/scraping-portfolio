import scrapy


class LvSpider(scrapy.Spider):
    name = 'lv'
    cat1 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=69&ordenationId=0&currentPage={n}' for n in range(1, 60)]
    cat2 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=70&ordenationId=0&currentPage={n}' for n in range(1, 40)]
    cat3 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=70&ordenationId=0&currentPage={n}' for n in range(1, 50)]
    cat4 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=72&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat5 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=92&ordenationId=0&currentPage={n}' for n in range(1, 20)]
    cat6 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=101&ordenationId=0&currentPage={n}' for n in range(1, 30)]
    cat7 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=90&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat8 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=78&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat9 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=183&ordenationId=0&currentPage={n}' for n in range(1, 6)]
    cat10 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=91&ordenationId=0&currentPage={n}' for n in range(1, 6)]
    cat11 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=184&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat12 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=97&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat13 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=151&ordenationId=0&currentPage={n}' for n in range(1, 5)]
    cat14 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=110&ordenationId=0&currentPage={n}' for n in range(1, 20)]
    cat15 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=82&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat16 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=161&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat17 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=109&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat18 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=89&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat19 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=111&ordenationId=0&currentPage={n}' for n in range(1, 10)]
    cat20 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=154&ordenationId=0&currentPage={n}' for n in range(1, 15)]
    cat21 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=113&ordenationId=0&currentPage={n}' for n in range(1, 10)]
    cat22 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=153&ordenationId=0&currentPage={n}' for n in range(1, 10)]
    cat23 = [f'https://livencasa.com/shared/searchfilter?categoryERPCode=75&ordenationId=0&currentPage={n}' for n in range(1, 10)]

    start_urls = cat1 + cat2 + cat3 + cat4 + cat5 + cat6 + cat7 + cat8 + cat9 + cat10 + cat11 + cat12 + cat13 + cat14 + cat15 + cat16 + cat17 + cat18 + cat19 + cat20 + cat21 + cat22 + cat23

    def parse(self, response, **kwargs):
        for url in response.xpath('//a[@class="box-produtoLista"]//@href'):
            yield scrapy.Request(url.extract(), self.parse2)

    def parse2(self, response):
        att_names = response.xpath('//table[@class="table specs-tab"]//th//text()').extract()
        att_values = response.xpath('//table[@class="table specs-tab"]//td//text()').extract()
        attributes = ""
        for att_name, att_value in zip(att_names, att_values):
            attributes = attributes + " | " + att_name + ": " + att_value
        attributes = attributes[3:]
        script = response.text
        sku = script[script.find('"/shared/shippingsimulate?erpCode=" + ')+38:script.find('+ "&zipCode=" + zipCode')-1]
        yield {
            'sku':sku,
            'name':response.xpath('//h1[@class="product-title d-none d-lg-block"]//text()').get(),
            'code':response.xpath('//div[@class="text-muted d-none d-lg-block mb-2"]//text()').get(),
            'desc':response.xpath('//div[@class="col-12 description-tab"]//text()').extract(),
            'attributes':attributes,
            'image':response.xpath('//img[@class="img-fluid product-image"]//@src').extract(),
            'url':response.url
        }
