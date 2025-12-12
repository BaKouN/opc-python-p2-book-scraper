from urllib.parse import urljoin
import csv
from datetime import datetime

import requests
from bs4 import BeautifulSoup

def scrape_book(url):
    """Scrape book data from a single book page."""
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    return {
        "product_page_url": url,
        "upc": soup.find("th", string="UPC").find_next_sibling("td").text,
        "title": soup.find("h1").text,
        "price_including_tax": soup.find("th", string="Price (incl. tax)").find_next_sibling("td").text,
        "price_excluding_tax": soup.find("th", string="Price (excl. tax)").find_next_sibling("td").text,
        "number_available": soup.find("th", string="Availability").find_next_sibling("td").text.split("(")[1].split(" ")[0],
        "product_description": soup.find("div", id="product_description").find_next_sibling("p").text,
        "category": soup.find("ul", class_="breadcrumb").find_all("li")[2].text.strip(),
        "review_rating": soup.find("p", class_="star-rating")["class"][1],
        "image_url": urljoin(url, soup.find("img")["src"]),
    }


def generate_filename(category):
    """Generate a filename with category and date."""
    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return f"{category}_list_{date_str}.csv"


def save_to_csv(data, filename=None):
    """Save book data to a CSV file."""
    if filename is None:
        filename = generate_filename(data["category"])
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=data.keys())
        writer.writeheader()
        writer.writerow(data)


def main():
    """Entry point for the script."""
    url = "https://books.toscrape.com/catalogue/scott-pilgrims-precious-little-life-scott-pilgrim-1_987/index.html"
    book_data = scrape_book(url)
    save_to_csv(book_data)
    print(book_data)


if __name__ == "__main__":
    main()