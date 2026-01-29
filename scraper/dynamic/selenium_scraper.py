from scraper.utils.selenium_driver import get_driver
from scraper.static.bs4_scraper import scrape_static
from bs4 import BeautifulSoup
from scraper.extractors.email_extractor import extract_emails
from scraper.extractors.phone_extractor import extract_phones
from selenium.common.exceptions import WebDriverException, TimeoutException

def scrape_dynamic(site):
    driver = None

    try:
        # --- PRIMARY STRATEGY: SELENIUM ---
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
            "status": "success_dynamic",
            "error": ""
        }

    except (TimeoutException, WebDriverException) as e:
        # --- AUTO-DOWNGRADE TO STATIC ---
        try:
            static_result = scrape_static(site)
            static_result["status"] = "success_static_fallback"
            static_result["error"] = f"Selenium failed: {str(e)}"
            return static_result

        except Exception as fallback_error:
            return {
                "company": site["company"],
                "emails": [],
                "phones": [],
                "source": site["url"],
                "status": "failed_dynamic_and_static",
                "error": f"Selenium error: {str(e)} | Static error: {str(fallback_error)}"
            }

    except Exception as e:
        return {
            "company": site["company"],
            "emails": [],
            "phones": [],
            "source": site["url"],
            "status": "failed_dynamic",
            "error": str(e)
        }

    finally:
        if driver:
            driver.quit()
