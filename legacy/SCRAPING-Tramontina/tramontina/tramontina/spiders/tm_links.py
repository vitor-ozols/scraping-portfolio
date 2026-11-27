import scrapy, json

data = 'C:\\Users\\example-user\\PycharmProjects\\Scrapping_Tramontina\\tramontina\\ids.txt'
reader = open(data, 'r')

class TmLinksSpider(scrapy.Spider):
    name = 'tm_links'
    start_urls = [f"https://www.tramontinastore.com/api/catalog_system/pub/products/search/?fq=productId:{i}" for i in reader]

    def parse(self, response, **kwargs):

        dados = json.loads(response.text)

        try:
            produto = str(dados[0]['link']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            produto=""
            pass

        try:
            code = str(dados[0]['productId']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            code = ""
            pass

        try:
            name = str(dados[0]['productName']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            name = ""
            pass

        try:
            desc = str(dados[0]['description']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            desc = ""
            pass

        try:
            info = str(dados[0]['productinfo'][0]).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            info = ""
            pass

        try:
            info_g = str(dados[0]['Informações Gerais'][0]).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            info_g = ""

        try:
            ean = str(dados[0]['items'][0]['ean']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            ean = ""
            pass

        try:
            kit = str(ados[0]['Itens'][0]).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            kit = ""
            pass

        try:
            image_json = dados[0]['items'][0]['images']
        except:
            image_json = ""
            pass

        try:
            it = ""
            images = ""
            for i in image_json:
                it = i['imageUrl']
                images = it + " | " + images
        except:
            images = ""
            pass

        try:
            desenho = str(dados[0]['Imagem'][0]).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            desenho = ""
            pass

        try:
            video = str(dados[0]['items'][0]['Videos']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            video = ""
            pass

        try:
            garantia = str(dados[0]['Garantia']).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            garantia = ""
            pass

        try:
            files = str(dados[0]['Download'][0]).replace('\n',"<br>").replace('\r',"<br>").replace('\t'," | ")
        except:
            files = ""
            pass

        yield {

            'url':response,
            'produto':produto,
            'code':code,
            'name':name,
            'desc':desc,
            'info':info,
            'info_g':info_g,
            'ean':ean,
            'kit':kit,
            'images':images,
            'desenho':desenho,
            'video':video,
            'garantia':garantia,
            'files':files

        }
