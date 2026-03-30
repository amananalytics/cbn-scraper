"""
NGN Exchange Rate Scraper
Author: Abdulrahman Sanni
Description: Fetches live NGN exchange rates from the open.er-api.com API
             and exports them to a timestamped CSV file.
"""

import requests
import csv
import os
from datetime import datetime


API_URL = "https://open.er-api.com/v6/latest/NGN"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

MAJOR_CURRENCIES = ["USD", "GBP", "EUR", "CAD", "JPY", "CNY", "GHS", "ZAR", "AED"]


def fetch_rates():
    print(f"Fetching live NGN rates from: {API_URL}\n")
    response = requests.get(API_URL, headers=HEADERS, timeout=15)
    response.raise_for_status()
    data = response.json()
    if data.get("result") != "success":
        raise ValueError("API returned an unsuccessful response.")
    return data


def parse_rates(data):
    rates = data["rates"]
    last_updated = data.get("time_last_update_utc", "Unknown")
    records = []
    for currency, rate in rates.items():
        records.append({
            "Currency": currency,
            "Units per 1 NGN": round(rate, 6),
            "NGN per 1 Unit": round(1 / rate, 4) if rate != 0 else "N/A",
            "Last Updated": last_updated
        })
    return records


def save_to_csv(records, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(output_dir, f"ngn_rates_{timestamp}.csv")
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    return filename


def print_summary(records, last_updated):
    rate_map = {r["Currency"]: r["NGN per 1 Unit"] for r in records}
    print("=" * 50)
    print(f"  NGN EXCHANGE RATES  |  {datetime.now().strftime('%d %b %Y, %H:%M')}")
    print(f"  Last Updated: {last_updated[:16]}")
    print("=" * 50)
    for code in MAJOR_CURRENCIES:
        if code in rate_map:
            print(f"  1 {code:<5} = N {rate_map[code]:>12,.4f}")
    print("=" * 50)


def run():
    try:
        data = fetch_rates()
        records = parse_rates(data)
        last_updated = data.get("time_last_update_utc", "")
        print_summary(records, last_updated)
        filepath = save_to_csv(records)
        print(f"\n✓ Data saved to: {filepath}")
        print(f"✓ Total currencies fetched: {len(records)}\n")
    except requests.exceptions.RequestException as e:
        print(f"\n✗ Network error: {e}")
    except ValueError as e:
        print(f"\n✗ Data error: {e}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")


if __name__ == "__main__":
    run()
