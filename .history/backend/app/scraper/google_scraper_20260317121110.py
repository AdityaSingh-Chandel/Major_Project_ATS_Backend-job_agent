from scraper.base_scraper import BaseScraper


class GoogleScraper(BaseScraper):

    BASE_URL = "https://careers.google.com/jobs/results/"

    def fetch_jobs(self):
        html = self.fetch_page(self.BASE_URL)

        if not html:
            return []

        soup = self.parse_html(html)

        jobs = []

        # NOTE: This is basic and may need adjustment
        cards = soup.find_all("a", href=True)

        for card in cards[:20]:  # limit for now
            title = card.text.strip()

            if "engineer" in title.lower():
                job = {
                    "title": title,
                    "company": "Google",
                    "location": "Unknown",
                    "description": "",
                    "apply_link": "https://careers.google.com" + card["href"]
                }

                jobs.append(job)

        return jobs