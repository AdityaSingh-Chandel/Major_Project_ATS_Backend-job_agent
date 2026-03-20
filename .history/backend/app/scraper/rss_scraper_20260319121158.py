import requests
import xml.etree.ElementTree as ET


class RSSScraper:

    BASE_URL = "https://www.indeed.com/rss"

    def fetch_jobs(self, role="software engineer", location="India"):
        params = {
            "q": role,
            "l": location
        }

        response = requests.get(self.BASE_URL, params=params)

        if response.status_code != 200:
            return []

        jobs = []

        root = ET.fromstring(response.content)

        for item in root.findall(".//item"):
            title = item.find("title").text if item.find("title") is not None else ""
            link = item.find("link").text if item.find("link") is not None else ""
            description = item.find("description").text if item.find("description") is not None else ""

            jobs.append({
                "title": title,
                "company": self.extract_company(title),
                "location": location,
                "description": description,
                "apply_link": link
            })

        return jobs

    def extract_company(self, title):
        # basic heuristic (can improve later)
        if "-" in title:
            parts = title.split("-")
            return parts[-1].strip()
        return "Unknown"