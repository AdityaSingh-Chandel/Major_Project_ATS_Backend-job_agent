from notifier.email_sender import send_email

dummy_result = {
    "high_priority": [
        {
            "title": "Backend Engineer",
            "company": "Amazon",
            "country": "India",
            "experience": 2,
            "apply_link": "https://example.com"
        }
    ],
    "other_matches": []
}

send_email("your_email@gmail.com", dummy_result)