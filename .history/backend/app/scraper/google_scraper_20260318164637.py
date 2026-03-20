from playwright.sync_api import sync_playwright


class GoogleScraper:

    BASE_URL = "https://careers.google.com/jobs/results/"

    def fetch_jobs(self):
        jobs = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # capture network responses
            responses = []

            def handle_response(response):
                if "jobs" in response.url:
                    try:
                        responses.append(response.json())
                    except:
                        pass

            page.on("response", handle_response)

            page.goto(self.BASE_URL, timeout=60000)
            page.wait_for_timeout(5000)

            browser.close()

        # parse captured API data
        for res in responses:
            if isinstance(res, dict) and "jobs" in res:
                for job in res["jobs"]:
                    jobs.append({
                        "title": job.get("title", ""),
                        "company": "Google",
                        "location": ", ".join(job.get("locations", [])),
                        "description": job.get("description", ""),
                        "apply_link": "https://careers.google.com/jobs/results/" + job.get("id", "")
                    })

        return jobs







# from playwright.sync_api import sync_playwright


# class GoogleScraper:

#     BASE_URL = "https://careers.google.com/jobs/results/"

#     def fetch_jobs(self):
#         jobs = []

#         with sync_playwright() as p:
#             browser = p.chromium.launch(headless=True)
#             page = browser.new_page()

#             page.goto(self.BASE_URL, timeout=60000)

#             # wait for jobs to load
#             page.wait_for_timeout(5000)

#             # cards = page.query_selector_all("a")
#             cards = page.query_selector_all("div[role='listitem']")

#             # for card in cards[:30]:
#             #     title = card.inner_text().strip()

#             #     if "engineer" in title.lower():
#             #         href = card.get_attribute("href")

#             #         if href:
#             #             job = {
#             #                 "title": title,
#             #                 "company": "Google",
#             #                 "location": "Unknown",
#             #                 "description": "",
#             #                 "apply_link": "https://careers.google.com" + href
#             #             }
#             #             jobs.append(job) 

#             for card in cards:
#                 title_el = card.query_selector("h3")

#                 if title_el:
#                     title = title_el.inner_text()

#                     job = {
#                         "title": title,
#                         "company": "Google",
#                         "location": "Unknown",
#                         "description": "",
#                         "apply_link": self.BASE_URL
#                     }

#                     jobs.append(job)

#             browser.close()

#         return jobs


















# # from scraper.base_scraper import BaseScraper


# # class GoogleScraper(BaseScraper):

# #     BASE_URL = "https://careers.google.com/jobs/results/"

# #     def fetch_jobs(self):
# #         html = self.fetch_page(self.BASE_URL)

# #         if not html:
# #             return []

# #         soup = self.parse_html(html)

# #         jobs = []

# #         # NOTE: This is basic and may need adjustment
# #         cards = soup.find_all("a", href=True)

# #         for card in cards[:20]:  # limit for now
# #             title = card.text.strip()

# #             if "engineer" in title.lower():
# #                 job = {
# #                     "title": title,
# #                     "company": "Google",
# #                     "location": "Unknown",
# #                     "description": "",
# #                     "apply_link": "https://careers.google.com" + card["href"]
# #                 }

# #                 jobs.append(job)

# #         return jobs