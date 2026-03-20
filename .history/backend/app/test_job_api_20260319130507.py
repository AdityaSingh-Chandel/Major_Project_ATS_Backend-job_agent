from scraper.job_api import JobAPIScraper

API_KEY = "d4286a3344msh7dab07867347983p16eb38jsn5a3b5276c8db"  # 🔴 replace this

scraper = JobAPIScraper(API_KEY)

jobs = scraper.fetch_jobs()

print(f"\nTotal jobs fetched: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)