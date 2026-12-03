import html
import httpx
import os
from dotenv import load_dotenv
from email_model import EmailModel

load_dotenv()
BREVO_API_KEY = os.getenv("BREVO_API_KEY")
BREVO_URL = "https://api.brevo.com/v3/smtp/email"


async def send_otp_email(email: EmailModel):

    subject = email.subject

    payload = {
        "sender": {"email": email.sender_email, "name": email.sender_name},
        "to": [{"email": email.receiver}],
        "subject": subject,
        "textContent": (email.body),
    }

    headers = {
        "api-key": BREVO_API_KEY,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    async with httpx.AsyncClient(timeout=15.0) as client:

        response = await client.post(BREVO_URL, json=payload, headers=headers)

        response.raise_for_status()

        return response.json()
