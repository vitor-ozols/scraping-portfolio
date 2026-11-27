import scrapy

def description_replacer(text):
    desc_dict = {
        '\\n':"",
        "\n":"",
        '\t':"",
        '\\t':"",
        '\\r':"",
        '\r':'',
        "  ": " ",
        "'', ":"",
        ", '    ', ":"",
        ", ' '":""
    }
    while True:
        c = True
        for key, value in desc_dict.items():
            if key in text:
                text = str(text).replace(key, value)
                c = False
        if c == True:
            break
    return text

class BlSpider(scrapy.Spider):
    name = 'bl'

    start_urls = ['http://blumenau.ind.br/']

    def parse(self, response, **kwargs):
        name = description_replacer(str(response.xpath('//div[@class="right"]//h2//text()').get()))
        desc = description_replacer(str(response.xpath('//div[@class="box-descricao-especificacao descricao"]//text()').extract()))
        codes = response.xpath('//div[@class="refpro"]//text()')
        for code in codes:
            pass



        pass
