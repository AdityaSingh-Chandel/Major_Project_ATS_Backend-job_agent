from scraper.job_api import JobAPIScraper
from pipeline.job_processor import JobProcessor
from storage.cache_manager import CacheManager
from matcher.preference_matcher import PreferenceMatcher
from storage.json_store import get_all_users
from notifier.email_sender import send_email

import os

class WeeklyAgent:

    def run(self):

        cache = CacheManager()
        jobs = cache.load_jobs()

        # Fetch only if cache empty
        if not jobs:
            api = JobAPIScraper(os.getenv("RAPIDAPI_KEY"))
            raw_jobs = api.fetch_jobs()

            processor = JobProcessor()
            jobs = processor.process_jobs(raw_jobs)

            cache.save_jobs(jobs)

        matcher = PreferenceMatcher()
        users = get_all_users()

        for user in users:
            result = matcher.match(jobs, user)

            send_email(user["email"], result)