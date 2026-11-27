"""Read dynamically rendered color swatches and export them to CSV."""

import argparse
import csv
from pathlib import Path
from urllib.parse import urljoin

from playwright.sync_api import sync_playwright


def collect(url):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded")
        swatches = page.locator(".colour-grid__row a.colour-grid__item")
        swatches.first.wait_for(state="visible")
        return [
            {
                "name": swatch["name"],
                "url": urljoin(page.url, swatch["href"]) if swatch["href"] else "",
            }
            for swatch in swatches.evaluate_all(
                """links => links.map(link => ({
                    name: (link.getAttribute('aria-label') || link.textContent).trim(),
                    href: link.getAttribute('href')
                }))"""
            )
        ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    rows = collect(args.url)
    with args.output.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=["name", "url"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exported {len(rows)} swatches to {args.output}")


if __name__ == "__main__":
    main()
