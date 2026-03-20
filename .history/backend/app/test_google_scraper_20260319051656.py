from scraper.google_scraper import GoogleScraper

scraper = GoogleScraper()
jobs = scraper.fetch_jobs()

print(f"\nTotal jobs: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)