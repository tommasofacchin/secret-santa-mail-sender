import streamlit as st
import pandas as pd
import re
from pairing import generate_secret_santa_pairs
from email_client import send_secret_santa_email

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def is_valid_email(email: str) -> bool:
    return bool(EMAIL_REGEX.match(email or ""))

def add_participant():
    st.session_state.participants.append({"name": "", "email": ""})

def remove_participant(index: int):
    if 0 <= index < len(st.session_state.participants):
        st.session_state.participants.pop(index)


st.set_page_config(page_title="Secret Santa", page_icon="🎁")

st.title("Secret santa 🎁")
st.write("Add participants (name + email), then generate pairs and send emails.")

if "participants" not in st.session_state:
    st.session_state.participants = [
        {"name": "Tommaso", "email": "tommaso@example.com"},
    ]

st.subheader("Participants")

st.button("➕ Add participant", on_click=add_participant)

for i, p in enumerate(st.session_state.participants):
    cols = st.columns([3, 4, 1])
    with cols[0]:
        name = st.text_input("Name", value=p["name"], key=f"name_{i}")
    with cols[1]:
        email = st.text_input("Email", value=p["email"], key=f"email_{i}")
    with cols[2]:
        st.button("❌", key=f"remove_{i}", on_click=remove_participant, args=(i,))

    st.session_state.participants[i] = {"name": name.strip(), "email": email.strip()}

st.divider()

if st.button("Send mails"):
    participants = st.session_state.participants

    incomplete = [p for p in participants if not p["name"] or not p["email"]]
    if incomplete:
        st.error("Insert name and email for all participants. Emails are not sent.")
    else:
        invalid_email = [p for p in participants if not is_valid_email(p["email"])]
        if invalid_email:
            st.error("Some email addresses are invalid. Emails are not sent.")
        elif len(participants) < 2:
            st.error("Select at least 2 participants.")
        else:
            try:
                pairs = generate_secret_santa_pairs(participants)
            except Exception as e:
                st.error(f"Error generating pairs: {e}")
            else:
                errors = []
                sent = 0
                for pair in pairs:
                    giver = pair["giver"]
                    receiver = pair["receiver"]
                    try:
                        send_secret_santa_email(giver, receiver)
                        sent += 1
                    except Exception as e:
                        errors.append(f"{giver['email']}: {e}")

                st.success(f"Email sent: {sent}")
                if errors:
                    st.warning("Some mail are not sent:")
                    for err in errors:
                        st.write(f"- {err}")
