import scrapy

data = r'C:\Users\example-user\PycharmProjects\pythonProject\Leao Metais\links.txt'
reader = open(data, 'r')

class LmSpider(scrapy.Spider):
    name = 'lm'
    start_urls = [f"{i}" for i in reader]

    def parse(self, response, **kwargs):
        name = response.xpath('//div[@class="principal_galeria"]//a/@title').get()
        desc = str(response.xpath('/html/body/section/div/div/div/div/div[2]/div[2]//text()').extract()).replace('\n',"<br>").replace('\r',"<br>").replace('\\n','<br>').replace('\\r','<br>')
        cate = response.xpath('//h1//text()').get()
        imag = response.xpath('//div[@class="principal_galeria"]//@href').get()

        yield {
            'name':name,
            'desc':desc,
            'cate':cate,
            'imag':imag
        }

reader.close()
