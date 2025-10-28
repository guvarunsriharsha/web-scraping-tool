import pandas as pd
from src.utils import get_soup

def scrape_books(pages=1):
    """Scrape books from books.toscrape.com (a legal demo site)."""
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"
    results = []

    for page in range(1, pages + 1):
        url = base_url.format(page)
        print(f"Scraping: {url}")
        soup = get_soup(url)

        books = soup.select("article.product_pod")
        for b in books:
            title = b.h3.a["title"]
            price = b.select_one("p.price_color").text
            rating = b.select_one("p.star-rating")["class"][1]
            results.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Website": "Books to Scrape"
            })

    return pd.DataFrame(results)
