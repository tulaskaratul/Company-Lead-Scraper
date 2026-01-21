import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; KanalyticsScraper/1.0)"
}

def fetch(url, timeout=10):
    resp = requests.get(url, headers=HEADERS, timeout=timeout)
    resp.raise_for_status()
    return resp.text
