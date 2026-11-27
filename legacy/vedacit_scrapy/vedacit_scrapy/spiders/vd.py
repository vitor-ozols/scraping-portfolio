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

class VdSpider(scrapy.Spider):
    name = 'vd'
    start_urls = open(r'D:\Python\vedacit_scrapy\vedacit_scrapy\urls.txt').read().split('\n')

    def parse(self, response, **kwargs):
        name = response.xpath('//div[@class="description-product"]//h1//text()').get()
        desc = str(response.xpath('//div[@class="row info-description"]//text()').extract())
        desc = description_replacer(desc)
        applications = str(response.xpath('//div[@class="row area-aplication"]//div//text()').extract())
        applications = description_replacer(applications)
        modo = str(response.xpath('//div[@class="row mode-aplication"]//text()').extract())
        modo = description_replacer(modo)
        attributes = str(response.xpath('//div[@class="row info-feature"]//text()').extract())
        attributes = description_replacer(attributes)
        downloads = response.xpath('//a[@class="w-100 button button-reverse"]//@href').get()
        images = response.xpath('//div[@class="preview-pic tab-content"]//@src').extract()
        video = response.xpath('//a[@class="ytp-title-link yt-uix-sessionlink"]//@href').extract()

        for image in images:
            yield {
                'name':name,
                'desc':desc,
                'aplications':applications,
                'modo':modo,
                'attributes':attributes,
                'image':image,
                'downloads':downloads,
                'url': response.url,
                'video':video
            }
        pass
