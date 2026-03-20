from playwright.sync_api import sync_playwright


class GoogleScraper:

    BASE_URL = "https://careers.google.com/jobs/results/"

    def fetch_jobs(self):
        jobs = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            api_data = []

            # 🔥 Intercept API responses
            def handle_response(response):
                try:
                    if "jobs" in response.url:
                        data = response.json()
                        api_data.append(data)
                except:
                    pass

            page.on("response", handle_response)

            # page.goto(self.BASE_URL, timeout=60000)
            page.goto("https://careers.google.com/jobs/results/?q=software%20engineer", timeout=60000)
            page.wait_for_timeout(6000)  # allow API calls

            browser.close()

        # 🔥 Parse API data
        for data in api_data:
            if isinstance(data, dict) and "jobs" in data:
                for job in data["jobs"]:
                    jobs.append({
                        "title": job.get("title", ""),
                        "company": "Google",
                        "location": ", ".join(job.get("locations", [])),
                        "description": job.get("description", ""),
                        "apply_link": f"https://careers.google.com/jobs/results/{job.get('id', '')}"
                    })

        return jobs