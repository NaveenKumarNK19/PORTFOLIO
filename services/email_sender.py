"""Zero-cost Gmail SMTP sender using st.secrets."""

from __future__ import annotations

import os
import re
import smtplib
from email.message import EmailMessage

import streamlit as st

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _get_smtp_creds() -> tuple[str | None, str | None]:
    user, app_pw = None, None
    try:
        user = st.secrets.get("GMAIL_USER")
        app_pw = st.secrets.get("GMAIL_APP_PASSWORD")
    except Exception:
        pass
    user = user or os.getenv("GMAIL_USER")
    app_pw = app_pw or os.getenv("GMAIL_APP_PASSWORD")

    if user and app_pw and "your-" not in str(app_pw).lower():
        return str(user).strip(), str(app_pw).strip()
    return None, None


def send_contact_email(
    sender_name: str,
    sender_email: str,
    subject: str,
    message_body: str,
) -> tuple[bool, str]:
    """Send contact form message to Naveen via Gmail SMTP (SSL port 465)."""
    if not sender_name.strip() or not message_body.strip():
        return False, "Please enter your name and message."
    if not EMAIL_RE.match(sender_email.strip()):
        return False, "Please enter a valid email address so Naveen can reply."

    gmail_user, gmail_pw = _get_smtp_creds()
    if not gmail_user or not gmail_pw:
        return (
            False,
            "Direct SMTP is not configured in `st.secrets` yet. "
            "Please email **naveenkumargr70@gmail.com** directly or add `GMAIL_USER` & `GMAIL_APP_PASSWORD`.",
        )

    msg = EmailMessage()
    msg["Subject"] = f"[Portfolio Contact] {subject.strip() or 'New Message'} — from {sender_name.strip()}"
    msg["From"] = gmail_user
    msg["To"] = "naveenkumargr70@gmail.com"
    msg["Reply-To"] = sender_email.strip()
    msg.set_content(
        f"New message from your Streamlit Portfolio\n"
        f"{'=' * 44}\n"
        f"Name: {sender_name.strip()}\n"
        f"Email: {sender_email.strip()}\n"
        f"Subject: {subject.strip() or 'N/A'}\n\n"
        f"Message:\n{message_body.strip()}\n"
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=12) as server:
            server.login(gmail_user, gmail_pw)
            server.send_message(msg)
        return True, "Message sent to **naveenkumargr70@gmail.com**! Naveen will get back to you soon."
    except Exception as exc:
        return False, f"Could not send email ({exc}). You can reach Naveen directly at **naveenkumargr70@gmail.com**."
