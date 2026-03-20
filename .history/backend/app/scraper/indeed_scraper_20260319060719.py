import requests
from bs4 import BeautifulSoup


class IndeedScraper:

    BASE_URL = "https://in.indeed.com/jobs"

    def fetch_jobs(self, role="software engineer", location="India"):
        params = {
            "q": role,
            "l": location
        }

        # headers = {
        #     "User-Agent": "Mozilla/5.0"
        # }
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        response = requests.get(self.BASE_URL, params=params, headers=headers)

        if response.status_code != 200:
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []

        cards = soup.select("div.job_seen_beacon")

        for card in cards:
            title_tag = card.select_one("h2.jobTitle")
            company_tag = card.select_one("span.companyName")
            location_tag = card.select_one("div.companyLocation")
            link_tag = card.select_one("a")

            if title_tag and link_tag:
                job = {
                    "title": title_tag.text.strip(),
                    "company": company_tag.text.strip() if company_tag else "Unknown",
                    "location": location_tag.text.strip() if location_tag else "Unknown",
                    "description": "",
                    "apply_link": "https://in.indeed.com" + link_tag.get("href")
                }

                jobs.append(job)

        return jobs