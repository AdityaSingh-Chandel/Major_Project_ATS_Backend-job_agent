from playwright.sync_api import sync_playwright


class IndeedScraper:

    BASE_URL = "https://in.indeed.com/jobs?q=software+engineer&l=India"

    def fetch_jobs(self):
        jobs = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            page.goto(self.BASE_URL, timeout=60000)

            # wait for jobs to load
            # page.wait_for_selector("div.job_seen_beacon", timeout=10000)
            page.wait_for_timeout(6000)
            page.mouse.move(100, 100)   # simulate human

            cards = page.query_selector_all("div.job_seen_beacon")

            for card in cards:
                try:
                    title_el = card.query_selector("h2.jobTitle")
                    company_el = card.query_selector("span.companyName")
                    location_el = card.query_selector("div.companyLocation")
                    link_el = card.query_selector("a")

                    if title_el and link_el:
                        job = {
                            "title": title_el.inner_text().strip(),
                            "company": company_el.inner_text().strip() if company_el else "Unknown",
                            "location": location_el.inner_text().strip() if location_el else "Unknown",
                            "description": "",
                            "apply_link": "https://in.indeed.com" + link_el.get_attribute("href")
                        }

                        jobs.append(job)
                except:
                    continue

            browser.close()

        return jobs