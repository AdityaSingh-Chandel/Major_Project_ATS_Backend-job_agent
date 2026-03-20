import requests
from bs4 import BeautifulSoup


class BaseScraper:

    def fetch_page(self, url: str):
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Error fetching page: {e}")
            return None

    def parse_html(self, html: str):
        return BeautifulSoup(html, "html.parser")