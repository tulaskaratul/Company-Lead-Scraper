from scraper.utils.selenium_driver import get_driver
from bs4 import BeautifulSoup
from scraper.extractors.email_extractor import extract_emails
from scraper.extractors.phone_extractor import extract_phones
from selenium.common.exceptions import WebDriverException, TimeoutException

def scrape_dynamic(site):
    driver = None

    try:
        driver = get_driver()
        driver.set_page_load_timeout(20)
        driver.get(site["url"])

        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text(" ", strip=True)

        return {
            "company": site["company"],
            "emails": extract_emails(text),
            "phones": extract_phones(text),
            "source": site["url"],
            "status": "success",
            "error": ""
        }

    except TimeoutException as e:
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "timeout",
            "error": str(e)
        }

    except WebDriverException as e:
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "dns_or_network_error",
            "error": str(e)
        }

    except Exception as e:
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "failed",
            "error": str(e)
        }

    finally:
        if driver:
            driver.quit()
