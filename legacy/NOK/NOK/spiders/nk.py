import scrapy

class NkSpider(scrapy.Spider):
    name = 'nk'

    start_urls = ['https://ecatalog-na.fst.com/seals/metric/']

    def parse(self, response, **kwargs):
        for u in response.xpath('//header[@class="c-page-section__header"]//@href'):
            yield scrapy.Request('https://ecatalog-na.fst.com' + u.extract(), self.cat)

    def cat(self, response):
        pagination = response.xpath('//span[@class="c-pagination__status"]//text()').get()
        pages = int(pagination[-2:])
        actualPage = response.url
        for u in range(1, pages + 1):
            url = actualPage + f"?page=" + str(u) + "#resultItems"
            yield scrapy.Request(url, self.pagination)

    def pagination(self, response):
        for u in response.xpath('//a[@class="c-table__button  c-btn  c-btn--tertiary"]//@href'):
            yield scrapy.Request('https://ecatalog-na.fst.com' + u.extract(), self.prod)

    def prod(self, response):
        title = response.xpath('//h1[@class="c-heading-page"]//text()').get()

        att1_names = response.xpath('//dl[@class="c-definition-list  c-definition-list--small"]//dt//text()')
        att1_values = response.xpath('//dl[@class="c-definition-list  c-definition-list--small"]//dd//text()')
        attributes_1 = ""
        for name, value in zip(att1_names, att1_values):
            attributes_1 = attributes_1 + " | " + name.get() + ": " + value.get()
        table_1 = attributes_1[3:]

        contents = response.xpath('//h2[@class="c-heading-section"]//text()').get()

        attributes_2 = ""
        for n in range(1,9999):
            nameX = '/html/body/div[2]/div[4]/main/section[2]/div/div[1]/dl/dt[' + str(n) + ']//text()'
            valueX = '/html/body/div[2]/div[4]/main/section[2]/div/div[1]/dl/dd[' + str(n) + ']//text()'
            try:
                attributes_2 = attributes_2 + " | " + response.xpath(nameX).get() + ": " + response.xpath(valueX).get()
            except:
                break
        table_2 = attributes_2[3:]

        attributes_3 = ""
        for n in range(1,9999):
            nameX = '/html/body/div[2]/div[4]/main/section[2]/div/div[2]/dl/dt[' + str(n) + ']//text()'
            valueX = '/html/body/div[2]/div[4]/main/section[2]/div/div[2]/dl/dd[' + str(n) + ']//text()'
            try:
                attributes_3 = attributes_3 + " | " + response.xpath(nameX).get() + ": " + response.xpath(valueX).get()
            except:
                break
        table_3 = attributes_3[3:]

        dataSheet = response.xpath('//a[@data-eventaction="Product data sheet"]//@href').get()
        materialDataSheet = response.xpath('//a[@data-eventaction="Material data sheet"]//@href').get()
        cadPage = response.xpath('//a[@data-eventaction="CAD file"]//@href').get()
        images = response.xpath('//div[@class="c-panel__col"]//@src').extract()

        yield {
            'name': title,
            'contents': contents,
            'table_1': table_1,
            'table_2': table_2,
            'table_3': table_3,
            'data_sheet': dataSheet,
            'material_data_sheet': materialDataSheet,
            'cad_page': cadPage,
            'images': images,
            'page': response.url
        }
