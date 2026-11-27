import scrapy

#replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")


class FnSpider(scrapy.Spider):
    name = 'fn'

    start_urls = [f'https://www.fani.com.br/produtos/?_s=&_p={i}' for i in range(1,55)]

    def parse(self, response, **kwargs):

        l = response.xpath('//div[@class="box-produto"]//@href')
        for ll in l:
            link = ll.extract()
            yield scrapy.Request(link, self.parse2)

    def parse2(self, response, **kwargs):

        name = str(response.xpath('//h2[@class="titulo small"]//text()')[0].get()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        linh = str(response.xpath('//h4').get()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        code = str(response.xpath('//div[@class="opc-order1"]//span[@class="cr"]//text()').get()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        desc = str(response.xpath('//div[@class="box-conteudo"]//text()').extract()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        desc2 = str(response.xpath('//div[@class="texto"]//p//text()').get()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        cores = str(response.xpath('//span[@class="toltip"]').extract()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        down = str(response.xpath('//div[@class="download-opcs"]//a/@href').extract()).replace('\n',"").replace("\t", "").replace('\r', "").replace("\\n", "").replace("\\r", "").replace("\\t", "")
        imgs = response.xpath('//div[@class="galeriaProduto"]//img/@data-src')

        for i in imgs:

            im_f = i.extract()

            yield {
                'url':response.xpath,
                'code':code,
                'name':name,
                'linh':linh,
                'desc1':desc,
                'desc2':desc2,
                'color':cores,
                'down':down,
                'image':im_f
            }
