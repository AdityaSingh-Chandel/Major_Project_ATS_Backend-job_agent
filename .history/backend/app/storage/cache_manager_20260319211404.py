import json
import time
import os

# CACHE_FILE = "app/data/cached_jobs.json"
CACHE_FILE = os.path.join(os.path.dirname(__file__), "../data/cached_jobs.json")

TTL = 7 * 24 * 60 * 60  # 7 days

class CacheManager:

    def save_jobs(self, jobs):
        data = {
            "timestamp": time.time(),
            "jobs": jobs
        }

        with open(CACHE_FILE, "w") as f:
            json.dump(data, f, indent=4)

    def load_jobs(self):
        if not os.path.exists(CACHE_FILE):
            return []

        with open(CACHE_FILE, "r") as f:
            data = json.load(f)

        if time.time() - data["timestamp"] > TTL:
            return []  # expired

        return data["jobs"]