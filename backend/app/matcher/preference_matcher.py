class PreferenceMatcher:

    def match(self, jobs, user):
        high_priority = []
        other = []

        for job in jobs:

            title_match = any(r.lower() in job["title"].lower() for r in user["roles"])
            country_match = user["country"].lower() in job["country"].lower()
            exp_match = job["experience"] >= user["experience"]

            if title_match and country_match and exp_match:
                high_priority.append(job)
            elif title_match or country_match:
                other.append(job)

        return {
            "high_priority": high_priority,
            "other_matches": other
        }