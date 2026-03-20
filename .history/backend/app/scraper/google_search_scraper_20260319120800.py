import requests
from bs4 import BeautifulSoup
from urllib.parse import quote


class GoogleSearchScraper:

    BASE_URL = "https://www.google.com/search?q="

    def fetch_jobs(self, role="software engineer", location="India"):
        query = f"{role} jobs {location} site:amazon.jobs OR site:careers.microsoft.com"
        url = self.BASE_URL + quote(query)

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []

        results = soup.select("div.g")

        for result in results:
            link_tag = result.find("a", href=True)
            title_tag = result.find("h3")

            if link_tag and title_tag:
                link = link_tag["href"]
                title = title_tag.text

                job = {
                    "title": title,
                    "company": self.extract_company(link),
                    "location": location,
                    "description": "",
                    "apply_link": link
                }

                jobs.append(job)

        return jobs

    def extract_company(self, link):
        if "amazon" in link:
            return "Amazon"
        elif "microsoft" in link:
            return "Microsoft"
        elif "google" in link:
            return "Google"
        return "Unknown"