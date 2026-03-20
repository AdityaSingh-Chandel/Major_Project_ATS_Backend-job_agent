from scraper.google_scraper import GoogleScraper

scraper = GoogleScraper()
jobs = scraper.fetch_jobs()

for job in jobs[:5]:
    print(job)