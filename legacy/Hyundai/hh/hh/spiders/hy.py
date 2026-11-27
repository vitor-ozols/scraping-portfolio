import scrapy

lista = open(r'C:\Users\example-user\PycharmProjects\pythonProject\Hyundai\lista.txt', encoding='utf-8').read().split('\n')

class HySpider(scrapy.Spider):

    name = 'hy'
    start_urls = [f'https://hce-part.com/search/?q={n}' for n in lista]

    def parse(self, response, **kwargs):
        url = 'https://hce-part.com/' +  response.xpath('//li[@class="res_row"]//@href').get()
        yield scrapy.Request(url, self.parse2)

    def parse2(self, response):

        title = str(response.xpath('//h1//text()').extract()).replace('\\n',"")
        category = str(response.xpath('//ol[@class="breadcrumb mhh-3"]//text()').extract()).replace('\\n',"")
        position = response.xpath('//*[contains(text(),"Number on catalog scheme:")]//span[@class="bold"]//text()').get()
        image = response.xpath('//div[@class="card-body"]//a[@data-lightbox="image"]//@href').get()
        compatible = str(response.xpath('//div[@class="card-body"]//div[@class="div_show_more"]//a//text()').extract()).replace('\\n',"")
        machinery_list = response.xpath('//*[@id="node-content"]//ul//li//@href').extract()
        machinery_list_text = str(response.xpath('//*[@id="node-content"]//ul//text()').extract()).replace('\\n',"")
        parts = str(response.css('.spare1_spare_item_with_pic span a::text').extract()).replace('\\n',"")

        yield {
            'title':title,
            'category':category,
            'position':position,
            'image':image,
            'compatible':compatible,
            'machinery_list':machinery_list,
            'machinery_list_text':machinery_list_text,
            'parts':parts,
            'url':response
        }
