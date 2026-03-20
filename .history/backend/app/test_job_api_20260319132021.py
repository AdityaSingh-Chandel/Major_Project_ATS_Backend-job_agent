from scraper.job_api import JobAPIScraper
from dotenv import load_dotenv
import os

# load env variables
load_dotenv()

API_KEY = os.getenv("RAPIDAPI_KEY")

scraper = JobAPIScraper(API_KEY)

jobs = scraper.fetch_jobs()

print(f"\nTotal jobs fetched: {len(jobs)}\n")

for job in jobs[:5]:
    print(job)