from app.scoring.ats_scorer import ATSScorer
# from nlp.resume_parser import ResumeParser


class JobMatcher:

    def __init__(self):
        self.scorer = ATSScorer()
        # self.parser = ResumeParser()

    def match_jobs(self, resume_text: str, jobs: list, role: str, locations: list):
        """
        Main function to:
        1. Filter jobs
        2. Match using ATS
        """

        # Parse resume once
        # parsed_resume = self.parser.parse(resume_text)
        parsed_resume = resume_text  # (because your scorer expects raw text)

        matched_jobs = []

        for job in jobs:

            # Step 1: Filter
            if not self._is_relevant(job, role, locations):
                continue

            # Step 2: ATS Match
            score, missing_skills = self.scorer.score_resume_with_jd(
                parsed_resume,
                job["description"]
            )

            matched_jobs.append({
                "job": job,
                "match_score": score,
                "missing_skills": missing_skills
            })

        return matched_jobs

    # -----------------------------
    # FILTER LOGIC
    # -----------------------------
    def _is_relevant(self, job, role, locations):
        title = job.get("title", "").lower()
        location = job.get("location", "").lower()


        # role_match = role.lower() in title
        role_match = any(word in title for word in role.lower().split())

        location_match = any(loc.lower() in location for loc in locations)

        print(title)
        print(location)
        print(job.get("job_apply_link"))

        return True

        return role_match and location_match