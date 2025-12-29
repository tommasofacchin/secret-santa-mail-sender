import requests
from typing import Dict
from config import BREVO_API_KEY, SENDER_EMAIL, SENDER_NAME

BREVO_SMTP_EMAIL_URL = "https://api.brevo.com/v3/smtp/email" 

def send_secret_santa_email(giver: Dict[str, str], receiver: Dict[str, str]) -> None:
    subject = "Your secret santa 🎁"
    html_content = f"""
    <html>
      <body>
        <p>Hi {giver['name']}!</p>
        <p>Your secret santa recipient is: <strong>{receiver['name']}</strong>.</p>
      </body>
    </html>
    """

    payload = {
        "sender": {"email": SENDER_EMAIL, "name": SENDER_NAME},
        "to": [{"email": giver["email"], "name": giver["name"]}],
        "subject": subject,
        "htmlContent": html_content,
    }

    headers = {
        "accept": "application/json",
        "api-key": BREVO_API_KEY,
        "content-type": "application/json",
    }

    response = requests.post(BREVO_SMTP_EMAIL_URL, json=payload, headers=headers)
    if not response.ok:
        raise RuntimeError(f"Error sending email to {giver['email']}: {response.status_code} {response.text}")
