import scrapy

class RcSpider(scrapy.Spider):

    name = 'rc'
    start_urls = [f'https://www.outletrocabrasil.com.br/catalogsearch/result/index/?p={i}&q=%2A' for i in range(1, 60)]

    def parse2(self, response, **kwargs):

        code = response.xpath('//*[@id="product-sku"]').xpath('@value').get()
        name = response.xpath('//*[@itemprop="name"]//text()').get()
        desc = response.xpath('//*[@itemprop="description"]//text()').extract()
        feat = str(response.xpath("//*[@class='col data']").extract()).replace('<td class="col data" data-th=',"").replace("</td>","").replace('">',': ').replace("\', \'"," | ").replace(' | "'," | ")
        image1 = response.css('img').xpath('@src').extract()[3]
        images =  str(response.xpath('//*[@type="text/x-magento-init"]').extract()[13]).replace('\\\\\\',"").replace("\\","")

        o = int(images.find('"full"'))
        ot = o + int(images[o: 999999999].find(".JPG"))
        links = images[int(o) : int(ot) + 4]
        images = images[int(o) + 5 : 999999999]
        while images.find('"full"') > -1:
            o = int(images.find('"full"'))
            ot = o + int(images[o: 999999999].find(".JPG"))
            text = images[int(o): int(ot) + 4]
            links = text + " | " + links
            images = images[int(o) + 5 : 999999999]

        yield {
            'link': response,
            'code': code,
            'name': name,
            'desc': desc,
            'feat': feat,
            'image1': image1,
            'links': links,
        }

    def parse(self, response, **kwargs):
        for i in response.xpath('//*[@class="product photo product-item-photo"]'):
            link = i.xpath('@href').extract()
            yield from response.follow_all(link, self.parse2)
