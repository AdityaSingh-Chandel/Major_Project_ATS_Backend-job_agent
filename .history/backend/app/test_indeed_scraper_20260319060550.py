from scraper.indeed_scraper import IndeedScraper

scraper = IndeedScraper()
jobs = scraper.fetch_jobs()

print(f"\nTotal jobs: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)