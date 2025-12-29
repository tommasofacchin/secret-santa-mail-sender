# Secret Santa mail sender 🎁

Mini web app to organize a fully automated Secret Santa: you add participants, generate valid random pairings, and send personalized emails with each person’s gift recipient using Brevo.

***

## Features

- Manage the participant list (name + email) through a Streamlit UI with dynamic fields.
- Generate random Secret Santa pairings ensuring nobody is assigned to themselves.
- Send personalized transactional emails to each participant via the Brevo API.
- Display a summary in the UI with the number of emails sent and any errors.

***

## Tech stack

- **Framework**: Streamlit (frontend + backend in Python).
- **Language**: Python 3.10+  
- **Email**: Brevo Transactional Email API over HTTP REST.
- **Config**: environment variables / `.env` file loaded via `python-dotenv`.
- **Deployment**: local run or optional deployment on Streamlit Cloud.

***

## Requirements and configuration

- Python 3.10+ installed.[1]
- Brevo account with:  
  - Active Transactional API key.  
  - Verified sender (email address or domain).

Brevo setup:

1. Create a Brevo account and generate an API key in the “SMTP & API” section.
2. Expose the key as an environment variable (or via `.env`):  
   - `BREVO_API_KEY="your_api_key"`  

***

## Project setup and run

Clone the repo and create a virtual environment:

```bash
git clone <repo-url>
cd secret-santa-mail-sender

python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows
# .venv\Scripts\activate

pip install -r requirements.txt
```

Example `requirements.txt`:

```txt
streamlit
requests
python-dotenv
```

Run locally:

```bash
streamlit run app.py
```

Then open the URL shown in the console (typically `http://localhost:8501`).

***

## Project structure (current)

```txt
Secret santa/
├─ app.py           # Streamlit entrypoint: UI and main flow
├─ pairing.py       # Secret Santa pairing logic
├─ email_client.py  # Brevo API email client
├─ config.py        # Config & environment variable loading
├─ requirements.txt
├─ .env             # Local config (API keys, etc. – do not commit)
└─ README.md
```

***

## How to use the app

- Use the “➕ Add participant” button to add rows and fill in `Name` / `Email` for all participants.
- Click the “Send mails” button.
- Wait for the process to complete and check the on‑screen summary for how many emails were sent and any reported errors.