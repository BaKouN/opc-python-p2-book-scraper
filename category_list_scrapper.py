# std lib
import sys
import os
import csv
from datetime import datetime
from urllib.parse import urljoin

# 3rd party
import requests
from bs4 import BeautifulSoup

# local
from single_book_scrapper import scrape_book, download_image, OUTPUT_DIR, REQUEST_TIMEOUT


def get_book_urls_from_page(soup, base_url):
    """Extract book URLs from a category page.

    Args:
        soup: BeautifulSoup object of the page
        base_url: Page URL (to build absolute URLs)

    Returns:
        List of absolute book URLs
    """
    book_urls = []
    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        # Link is inside <h3><a href="...">
        relative_url = article.find("h3").find("a")["href"]
        # Convert to absolute URL
        absolute_url = urljoin(base_url, relative_url)
        book_urls.append(absolute_url)

    return book_urls


def get_all_book_urls(category_url):
    """Get all book URLs from a category (for pagination).

    Args:
        category_url: URL of the first page of the category

    Returns:
        Tuple of (list of all book URLs, number of pages)
    """
    all_urls = []
    current_url = category_url
    page_count = 0

    while current_url:
        page_count += 1
        print(f"Scraping page {page_count}: {current_url}")
        response = requests.get(current_url, timeout=REQUEST_TIMEOUT)
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")

        # Get book URLs from this page
        book_urls = get_book_urls_from_page(soup, current_url)
        all_urls.extend(book_urls)

        # Look for "next" button for pagination
        next_button = soup.find("li", class_="next")
        if next_button:
            next_relative_url = next_button.find("a")["href"]
            current_url = urljoin(current_url, next_relative_url)
        else:
            current_url = None  # No more pages

    return all_urls, page_count


def scrape_category(category_url):
    """Scrape all books from a category.

    Args:
        category_url: URL of the category

    Returns:
        List of dictionaries containing each book's data
    """
    # 1. Get all book URLs
    book_urls, page_count = get_all_book_urls(category_url)
    print(f"Found {len(book_urls)} books across {page_count} page(s)")

    # 2. Scrape each book and download image
    books_data = []
    for i, url in enumerate(book_urls, 1):
        print(f"Scraping book {i}/{len(book_urls)}: {url}")
        book_data = scrape_book(url)
        books_data.append(book_data)

        # Download cover image (skip if scraping failed)
        if book_data["upc"] != "SCRAPING_ERROR":
            download_image(book_data["image_url"], book_data["title"], book_data["upc"])

    return books_data


def save_books_to_csv(books_data, filename=None):
    """Save a list of books to a CSV file in output directory.

    Args:
        books_data: List of dictionaries (one per book)
        filename: File name (optional, auto-generated if missing)
    """
    if not books_data:
        print("No data to save")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if filename is None:
        category = books_data[0]["category"]
        date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{category}_list_{date_str}.csv"

    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=books_data[0].keys())
        writer.writeheader()
        writer.writerows(books_data)  # writerows for multiple lines

    print(f"Data saved to {filepath}")


def main():
    """Scrape all books from a category and save to CSV."""
    # Default URL if none provided
    default_url = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"
    category_url = sys.argv[1] if len(sys.argv) > 1 else default_url

    books_data = scrape_category(category_url)
    save_books_to_csv(books_data)


if __name__ == "__main__":
    main()
