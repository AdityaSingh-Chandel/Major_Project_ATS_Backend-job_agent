from matcher.job_matcher import JobMatcher
from scraper.job_api import JobAPIScraper
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("RAPIDAPI_KEY")

scraper = JobAPIScraper(API_KEY)
matcher = JobMatcher()

jobs = scraper.fetch_jobs()

# dummy resume text
resume_text = "Python, FastAPI, Machine Learning, SQL"

matched = matcher.match_jobs(
    resume_text=resume_text,
    jobs=jobs,
    role="software engineer",
    locations=["India"]
)

print(f"\nMatched jobs: {len(matched)}\n")

for m in matched[:3]:
    print(m)