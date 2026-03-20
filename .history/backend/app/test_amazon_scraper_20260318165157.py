from scraper.amazon_scraper import AmazonScraper

scraper = AmazonScraper()
jobs = scraper.fetch_jobs()

print(f"Total jobs: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)