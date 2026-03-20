import requests
from bs4 import BeautifulSoup


class AmazonScraper:

    # BASE_URL = "https://www.amazon.jobs/en/search"
    BASE_URL = "https://www.amazon.jobs/en/search?base_query=software+engineer&loc_query=India"

    def fetch_jobs(self):
        params = {
            "keywords": "software engineer",
            "location": "India"
        }

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(self.BASE_URL, params=params, headers=headers)

        if response.status_code != 200:
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []

        # cards = soup.find_all("div", class_="job-tile")
        cards = soup.select("div.job-tile")

        for card in cards:
            title_tag = card.find("h3")
            location_tag = card.find("p", class_="location")
            link_tag = card.find("a", href=True)

            if title_tag and link_tag:
                job = {
                    "title": title_tag.text.strip(),
                    "company": "Amazon",
                    "location": location_tag.text.strip() if location_tag else "Unknown",
                    "description": "",
                    "apply_link": "https://www.amazon.jobs" + link_tag["href"]
                }

                jobs.append(job)

        return jobs