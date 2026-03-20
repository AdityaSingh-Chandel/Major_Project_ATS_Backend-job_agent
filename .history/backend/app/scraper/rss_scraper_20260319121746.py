import requests
import xml.etree.ElementTree as ET


class RSSScraper:

    BASE_URL = "https://in.indeed.com/rss"

    def fetch_jobs(self, role="developer", location=""):
        params = {
            "q": role,
            "l": location
        }

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        try:
            response = requests.get(self.BASE_URL, params=params, headers=headers, timeout=10)

            if response.status_code != 200:
                print("Request failed:", response.status_code)
                return []

            root = ET.fromstring(response.content)

            jobs = []

            for item in root.findall(".//item"):
                title = item.findtext("title", default="")
                link = item.findtext("link", default="")
                description = item.findtext("description", default="")

                jobs.append({
                    "title": title,
                    "company": self.extract_company(title),
                    "location": location if location else "India",
                    "description": description,
                    "apply_link": link
                })

            return jobs

        except Exception as e:
            print("Error:", e)
            return []

    def extract_company(self, title):
        if "-" in title:
            return title.split("-")[-1].strip()
        return "Unknown"