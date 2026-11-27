import scrapy, json

data = open(r'D:\Python\Peer\codes.txt', encoding='utf-8').read().split('\n')

class PrSpider(scrapy.Spider):
    name = 'pr'

    start_urls = data

    def parse(self, response, **kwargs):
        jsondata = json.loads(response.body_as_unicode())

        fab = jsondata['searchResponse']['itemList'][0]['manufacturerName']
        sku_site = jsondata['searchResponse']['itemList'][0]['itemNo']
        code = jsondata['searchResponse']['itemList'][0]['manufacturerPartNo']
        manufacturer_desc = jsondata['searchResponse']['itemList'][0]['manufacturerDescription']
        short_desc = jsondata['searchResponse']['itemList'][0]['shortDescriptions']['en']
        features = jsondata['searchResponse']['itemList'][0]['featuresAndBenefits']
        cat = jsondata['searchResponse']['itemList'][0]['breadcrumbs']['en']

        att = ""
        for r in jsondata['searchResponse']['itemList'][0]['attributes']:
            att = att + " | " + r['displayName'] + '(' +r['name'] + '): ' + r['value']
        att = att[3:]

        image = jsondata['searchResponse']['itemList'][0]['fullSizeImagePath']


        yield {
            'fab':fab,
            'sku_site':sku_site,
            'code':code,
            'manufacturer_desc':manufacturer_desc,
            'short_desc':short_desc,
            'features':features,
            'category':cat,
            'atrributes:':att,
            'image':image
        }
