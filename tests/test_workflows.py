import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scrapy.http import HtmlResponse

from catalog import CatalogSpider
from download_assets import read_manifest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class ScrapingTests(unittest.TestCase):
    def test_catalog_schedules_product_and_next_page(self):
        url = "http://example.test/"
        spider = CatalogSpider(url=url)
        response = HtmlResponse(url, body=(EXAMPLES / "index.html").read_bytes())
        self.assertEqual(
            [request.url for request in spider.parse(response)],
            [url + "valve.html", url + "page-2.html"],
        )

    def test_catalog_reads_nested_product_text_and_attributes(self):
        url = "http://example.test/valve.html"
        response = HtmlResponse(url, body=(EXAMPLES / "valve.html").read_bytes())
        product, = CatalogSpider(url=url).parse_product(response)
        self.assertEqual(product["name"], "Ball valve")
        self.assertEqual(product["attributes"], {"Material": "Brass", "Thread": "1/2 inch"})

    def test_manifest_rejects_path_traversal_before_any_download(self):
        with TemporaryDirectory() as directory:
            manifest = Path(directory) / "manifest.csv"
            manifest.write_text("url,filename\nhttps://example.test/image,../image.png\n")
            with self.assertRaisesRegex(ValueError, "simple filename"):
                read_manifest(manifest)
