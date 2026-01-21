import requests
from bs4 import BeautifulSoup
from scraper.extractors.email_extractor import extract_emails
from scraper.extractors.phone_extractor import extract_phones

def scrape_static(site):
    try:
        resp = requests.get(
            site["url"],
            timeout=10,
            verify=True  # keep SSL verification ON by default
        )
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        text = soup.get_text(" ", strip=True)

        return {
            "company": site["company"],
            "emails": extract_emails(text),
            "phones": extract_phones(text),
            "source": site["url"],
            "status": "success",
            "error": ""
        }

    except requests.exceptions.SSLError as e:
        # SSL-specific failure
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "ssl_error",
            "error": str(e)
        }

    except Exception as e:
        # Any other failure
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "failed",
            "error": str(e)
        }
