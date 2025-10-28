import requests
from bs4 import BeautifulSoup

def get_soup(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/125.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        # limit response size (avoid huge pages)
        text = response.text[:500000]
        return BeautifulSoup(text, "html.parser")
    except Exception as e:
        print(f"⚠️ Error fetching {url}: {e}")
        return BeautifulSoup("", "html.parser")
