from scraper.rss_scraper import RSSScraper

scraper = RSSScraper()
jobs = scraper.fetch_jobs()

print(f"\nTotal jobs: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)