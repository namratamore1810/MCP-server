import base64
from email.message import EmailMessage
# pyrefly: ignore [missing-import]
from googleapiclient.discovery import build
from auth import authenticate_google

def create_email_draft(to: str, subject: str, body: str) -> dict:
    """
    Creates a draft email in Gmail.
    """
    creds = authenticate_google()
    service = build('gmail', 'v1', credentials=creds)

    message = EmailMessage()
    message.set_content(body)
    message['To'] = to
    message['Subject'] = subject

    # Encode the message as base64url string
    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

    create_message = {
        'message': {
            'raw': encoded_message
        }
    }

    # Create the draft
    draft = service.users().drafts().create(userId="me", body=create_message).execute()
    return draft
