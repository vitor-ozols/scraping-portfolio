import scrapy

data = r'C:\Users\example-user\PycharmProjects\pythonProject\Google Maps\data.txt'
r = open(data, 'r', encoding="utf8").read().split('\n')

class MtSpider(scrapy.Spider):

    name = 'map'

    a = [f"https://www.google.com/maps/search/Auto+Elétrica+{str(i).replace(' ', '+')}" for i in r]
    o = [f"https://www.google.com/maps/search/Oficina+Mecânica+{str(i).replace(' ','+')}" for i in r]
    f = [f"https://www.google.com/maps/search/Funilaria+{str(i).replace(' ', '+')}" for i in r]
    c = [f"https://www.google.com/maps/search/Oficina+Caminhão+{str(i).replace(' ', '+')}" for i in r]
    d = [f"https://www.google.com/maps/search/Oficina+Diesel+{str(i).replace(' ', '+')}" for i in r]

    start_urls = a + o + f + c + d

    def parse(self, response, **kwargs):

        pass
