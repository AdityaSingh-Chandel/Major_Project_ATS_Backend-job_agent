from scraper.google_search_scraper import GoogleSearchScraper

scraper = GoogleSearchScraper()
jobs = scraper.fetch_jobs()

print(f"\nTotal jobs: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)