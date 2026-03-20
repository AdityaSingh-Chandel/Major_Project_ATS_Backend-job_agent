import requests


class JobAPIScraper:
    """
    Fetch jobs from JSearch API (RapidAPI)
    Optimized for minimal API usage (batch fetching)
    """

    BASE_URL = "https://jsearch.p.rapidapi.com/search"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_jobs(self, role="software engineer", location="India"):
        query = f"{role} in {location}"

        headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }

        params = {
            "query": query,
            "page": "1",
            "num_pages": "1"
        }

        try:
            response = requests.get(
                self.BASE_URL,
                headers=headers,
                params=params,
                timeout=30     # updated timeout for slower API responses :: from 15 to 30
            )

            if response.status_code != 200:
                print(f"[API ERROR] Status: {response.status_code}")
                return []

            data = response.json()

            return self._parse_jobs(data)

        except Exception as e:
            print(f"[EXCEPTION] {e}")
            return []

    # -----------------------------
    # INTERNAL PARSER
    # -----------------------------
    def _parse_jobs(self, data: dict):
        jobs = []

        for job in data.get("data", []):
            jobs.append({
                "title": job.get("job_title", ""),
                "company": job.get("employer_name", ""),
                "location": self._format_location(job),
                "description": self._clean_description(
                    job.get("job_description", "")
                ),
                "apply_link": job.get("job_apply_link", "")
            })

        return jobs

    # -----------------------------
    # HELPERS
    # -----------------------------
    def _format_location(self, job):
        city = job.get("job_city", "")
        country = job.get("job_country", "")

        return f"{city}, {country}".strip(", ")

    def _clean_description(self, text: str, max_length: int = 300):
        if not text:
            return ""

        # remove extra spaces/newlines
        text = " ".join(text.split())

        # trim length
        if len(text) > max_length:
            return text[:max_length] + "..."

        return text