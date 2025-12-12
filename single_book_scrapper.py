import sys
import os
from urllib.parse import urljoin
import csv
from datetime import datetime


OUTPUT_DIR = "output"

import requests
from bs4 import BeautifulSoup


# Field names for CSV export
BOOK_FIELDS = [
    "product_page_url",
    "upc",
    "title",
    "price_including_tax",
    "price_excluding_tax",
    "number_available",
    "product_description",
    "category",
    "review_rating",
    "image_url",
]


def create_error_book(url, error):
    """Create a book dict with error info."""
    return {field: "" for field in BOOK_FIELDS} | {
        "product_page_url": url,
        "upc": "SCRAPING_ERROR",
        "title": f"Error: {error}",
    }


def scrape_book(url):
    """Scrape book data from a single book page.

    Returns:
        dict with book data (upc='SCRAPING_ERROR' if failed)
    """
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        # Handle missing description (some books don't have one)
        desc_div = soup.find("div", id="product_description")
        description = desc_div.find_next_sibling("p").text if desc_div else ""

        return {
            "product_page_url": url,
            "upc": soup.find("th", string="UPC").find_next_sibling("td").text,
            "title": soup.find("h1").text,
            "price_including_tax": soup.find("th", string="Price (incl. tax)").find_next_sibling("td").text,
            "price_excluding_tax": soup.find("th", string="Price (excl. tax)").find_next_sibling("td").text,
            "number_available": soup.find("th", string="Availability").find_next_sibling("td").text.split("(")[1].split(" ")[0],
            "product_description": description,
            "category": soup.find("ul", class_="breadcrumb").find_all("li")[2].text.strip(),
            "review_rating": soup.find("p", class_="star-rating")["class"][1],
            "image_url": urljoin(url, soup.find("img")["src"]),
        }
    except Exception as e:
        print(f"Warning: Failed to scrape {url}: {e}")
        return create_error_book(url, e)


def save_to_csv(data, filename=None):
    """Save book data to a CSV file in output directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if filename is None:
        date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{data['upc']}_{date_str}.csv"

    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=data.keys())
        writer.writeheader()
        writer.writerow(data)


def main():
    """Scrape a single book and save to CSV."""
    # Default URL if none provided
    default_url = "https://books.toscrape.com/catalogue/scott-pilgrims-precious-little-life-scott-pilgrim-1_987/index.html"
    url = sys.argv[1] if len(sys.argv) > 1 else default_url

    book_data = scrape_book(url)
    save_to_csv(book_data)
    print(book_data)


if __name__ == "__main__":
    main()