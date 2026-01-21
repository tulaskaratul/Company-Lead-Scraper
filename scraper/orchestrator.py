from concurrent.futures import ThreadPoolExecutor
from scraper.classifier import split_sites
from scraper.static.bs4_scraper import scrape_static
from scraper.dynamic.selenium_scraper import scrape_dynamic
from scraper.normalizer.normalize import normalize
from scraper.utils.excel_writer import write_excel

OUTPUT = "output/contacts.xlsx"

def run():
    static_sites, dynamic_sites = split_sites()
    results = []

    with ThreadPoolExecutor(max_workers=10) as pool:
        results.extend(pool.map(scrape_static, static_sites))

    with ThreadPoolExecutor(max_workers=2) as pool:
        results.extend(pool.map(scrape_dynamic, dynamic_sites))

    print(f"Total records scraped: {len(results)}")

    cleaned = normalize(results)
    print(f"Records after normalization: {len(cleaned)}")

    write_excel(cleaned, OUTPUT)


