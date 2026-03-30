# CBN Exchange Rate Scraper

A Python web scraper that extracts official exchange rates from the **Central Bank of Nigeria (CBN)** website and exports them to a timestamped CSV file.

## Features

- Scrapes live exchange rate data directly from the CBN website
- Exports clean, structured data to CSV with a timestamp
- Prints a terminal summary of scraped rates
- Handles common network and parsing errors gracefully

## Tech Stack

- **Python 3.x**
- **requests** — HTTP requests
- **BeautifulSoup4** — HTML parsing
- **lxml** — Fast HTML parser backend
- **csv** — Built-in CSV export

## Setup

```bash
# Clone the repo
git clone https://github.com/amananalytics/cbn-scraper.git
cd cbn-scraper

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python scraper.py
```

## Output

Each run produces a CSV file in the `/output` folder named with the timestamp of the run, e.g.:

```
output/cbn_rates_2026-03-30_14-22-05.csv
```

The CSV contains all currency pairs published by the CBN, including buying and selling rates.

## Example Terminal Output

```
Fetching data from: https://www.cbn.gov.ng/rates/ExchRateByCurrency.html

=======================================================
  CBN EXCHANGE RATES  |  30 Mar 2026, 14:22
=======================================================
  Currency: US Dollar  |  Buying: 1380.58  |  Selling: 1381.58
  Currency: Pound Sterling  |  Buying: 1836.00  |  Selling: 1838.00
  ...
=======================================================

✓ Data saved to: output/cbn_rates_2026-03-30_14-22-05.csv
✓ Total currencies scraped: 22
```

## Use Case

This project is part of [NaijaMetrics](https://amananalytics.github.io/naijametrics) — a Nigerian economic intelligence dashboard — where live exchange rate data is used to power the FX section of the dashboard.

## Author

**Abdulrahman Sanni**  
[@amananalytics](https://github.com/amananalytics) · [@0xAman_](https://twitter.com/0xAman_)
