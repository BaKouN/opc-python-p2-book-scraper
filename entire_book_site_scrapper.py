# std lib
from urllib.parse import urljoin

# 3rd party
import requests
from bs4 import BeautifulSoup

# local
from category_list_scrapper import scrape_category, save_books_to_csv
from single_book_scrapper import REQUEST_TIMEOUT


BASE_URL = "https://books.toscrape.com/"


def get_all_category_urls():
    """Get all category URLs from the homepage.

    Returns:
        List of tuples (category_name, category_url)
    """
    response = requests.get(BASE_URL, timeout=REQUEST_TIMEOUT)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    # Categories are in the sidebar nav
    sidebar = soup.find("ul", class_="nav-list")
    category_links = sidebar.find("ul").find_all("li")

    # Pythonic version with list comprehension
    return [
        (
            link.find("a").text.strip(),
            urljoin(BASE_URL, link.find("a")["href"])
        )
        for link in category_links
    ]

def scrape_entire_site():
    """Scrape all books from all categories on the site."""
    categories = get_all_category_urls()
    print(f"Found {len(categories)} categories to scrape\n")

    for i, (name, url) in enumerate(categories, 1):
        print(f"\n{'='*50}")
        print(f"Category {i}/{len(categories)}: {name}")
        print(f"{'='*50}")

        books_data = scrape_category(url)
        save_books_to_csv(books_data)


def main():
    """Scrape entire Books to Scrape website (example usage)."""
    scrape_entire_site()


if __name__ == "__main__":
    main()
