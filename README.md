# Web Scraping Portfolio

Three Python workflows for collecting product data and assets. The examples run against a small local catalog with synthetic data.

[Browse the full source archive](legacy/) for the original projects, including distinct variants and project configuration.

| Workflow | Implementation | Output |
| --- | --- | --- |
| Product catalog | Scrapy follows product links and pagination, respects robots.txt and limits request concurrency per domain | JSON Lines with SKUs, product descriptions, specifications and image URLs |
| Color swatches | Playwright waits for JavaScript-rendered swatches and extracts their names and links | CSV |
| Asset downloader | Python streams HTTP downloads from a CSV manifest, validates filenames and writes each file atomically | Local files and a nonzero exit status on download failures |

## Run the demos

Requires Python 3.11 or newer. Create a virtual environment and install the dependencies from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium --only-shell
```

Serve the sample pages in a separate terminal.

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory examples
```

Run the workflows from the repository root.

```bash
mkdir -p out
scrapy runspider catalog.py -a url=http://127.0.0.1:8000/ -O out/catalog.jsonl
python color_swatches.py http://127.0.0.1:8000/colors.html out/colors.csv
python download_assets.py examples/assets.csv out/assets
```

The catalog should contain two products and the swatch export should contain two colors. The downloader should create `out/assets/valve-spec.txt`. Each successful download replaces any previous file with the same name.

To adapt the catalog or swatch extractor to a different page, update the selectors to match its markup. For your own download manifest, use the CSV columns `url,filename` with HTTP(S) URLs and unique, plain filenames.

```bash
python -m unittest discover -s tests
```
