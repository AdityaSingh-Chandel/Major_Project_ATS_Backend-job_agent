import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
import os

from notifier.email_formatter import format_email_content

load_dotenv()

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(to_email, result):

    subject = "Weekly Job Recommendations"

    body = format_email_content(result)

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = to_email

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL, PASSWORD)
            server.send_message(msg)

        print(f"Email sent to {to_email}")

    except Exception as e:
        print("Email error:", e)