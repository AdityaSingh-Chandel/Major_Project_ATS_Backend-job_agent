from scraper.job_api import JobAPIScraper

API_KEY = "YOUR_API_KEY_HERE"  # 🔴 replace this

scraper = JobAPIScraper(API_KEY)

jobs = scraper.fetch_jobs()

print(f"\nTotal jobs fetched: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)