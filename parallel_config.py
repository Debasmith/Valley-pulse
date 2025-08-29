import os
from dotenv import load_dotenv
load_dotenv()

PARALLEL_API_KEY = os.getenv("PARALLEL_API_KEY")
SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")