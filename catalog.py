"""Export a paginated product catalog as JSON Lines with Scrapy."""

from urllib.parse import urlsplit

import scrapy


def text(selector):
    return " ".join(" ".join(selector.xpath(".//text()").getall()).split())


class CatalogSpider(scrapy.Spider):
    name = "catalog"
    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "DOWNLOAD_DELAY": 0.5,
        "CONCURRENT_REQUESTS_PER_DOMAIN": 2,
        "FEED_EXPORT_ENCODING": "utf-8",
    }

    def __init__(self, url=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        address = urlsplit(url or "")
        if address.scheme not in {"http", "https"} or not address.hostname:
            raise ValueError("Provide a catalog URL via -a url=https://...")
        self.start_urls = [url]
        self.allowed_domains = [address.hostname]

    def parse(self, response, **kwargs):
        yield from response.follow_all(
            css="a.box-produtoLista::attr(href)", callback=self.parse_product
        )
        next_page = response.css('a[rel="next"]::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_product(self, response):
        title = text(response.css("h1.product-title"))
        if not title:
            self.logger.warning("Product title missing at %s", response.url)
            return

        attributes = {}
        for row in response.css("table.specs-tab tr"):
            label, value = text(row.css("th")), text(row.css("td"))
            if label and value:
                attributes[label] = value

        yield {
            "sku": response.css("[data-sku]::attr(data-sku)").get(),
            "name": title,
            "description": text(response.css(".description-tab")),
            "attributes": attributes,
            "images": [
                response.urljoin(source)
                for source in response.css("img.product-image::attr(src)").getall()
            ],
            "url": response.url,
        }
