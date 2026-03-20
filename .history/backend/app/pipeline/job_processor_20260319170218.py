import re

COUNTRY_MAP = {
    "IN": "India",
    "US": "USA",
    "GB": "UK"
}

class JobProcessor:

    def process_jobs(self, jobs):
        processed = []

        for job in jobs:
            processed.append({
                "title": job["title"],
                "company": job["company"],
                "location": job["location"],
                "country": self._extract_country(job),
                "experience": self._extract_experience(job["description"]),
                "apply_link": job["apply_link"],
                "description": job["description"]
            })

        return processed

    def _extract_country(self, job):
        country = job.get("location", "").split(",")[-1].strip()
        return COUNTRY_MAP.get(country, country)

    def _extract_experience(self, text):
        match = re.search(r'(\d+)\+?\s*years?', text.lower())
        return int(match.group(1)) if match else 0