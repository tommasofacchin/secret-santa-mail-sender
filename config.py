import os
from dotenv import load_dotenv

load_dotenv()

BREVO_API_KEY = os.getenv("BREVO_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_NAME = os.getenv("SENDER_NAME", "Secret Santa Bot")

if not BREVO_API_KEY:
    raise RuntimeError("BREVO_API_KEY not found in .env file.")
