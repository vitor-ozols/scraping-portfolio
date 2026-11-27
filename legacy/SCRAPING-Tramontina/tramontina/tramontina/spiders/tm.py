import scrapy, json

class TmSpider(scrapy.Spider):
    name = 'tm'
    start_urls = [f'https://recs.richrelevance.com/rrserver/api/find/v1/92a815c607aff217?lang=pt&query=***&log=true&placements=search_page.find&start={i}&rows=1&rcs=REPLACE_IDENTIFIER&ts=0000000000000&userId=&sessionId=REPLACE_ME&sort=' for i in range(1, 9028)]

    def parse(self, response, **kwargs):

        dados = json.loads(response.text)

        link = dados['placements'][0]['docs'][0]['linkId']
        id = dados['placements'][0]['docs'][0]['id']

        yield {
            'url':link,
            'id': id
        }
