# Company Contact Scraper

Production-grade web scraping pipeline to collect company contact data
from static and dynamic websites with automatic fallback handling.

## Features
- Batch scraping from Excel input
- Static sites via BeautifulSoup
- Dynamic sites via Selenium
- Auto-downgrade from Selenium → Requests on failure
- SSL & DNS failure handling
- Excel output with status and error diagnostics

## Project Structure

scraper/
├── static/
├── dynamic/
├── extractors/
├── normalizer/
└── utils/


## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
### 2. Prepare input

Add company URLs to:
```bash
input/batch_urls.xlsx
```

Columns required:

company

url

type (static | dynamic)

### 3. Run
```bash
python main.py
```
### 4. Output

Results will be generated in:
```bash
output/contacts.xlsx
```
Notes

Some websites intentionally hide contact details behind forms.

Empty fields are expected and logged as data availability signals.
