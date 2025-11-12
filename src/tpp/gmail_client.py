import os
import pickle
from pathlib import Path

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from pydantic import BaseModel

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


class Email(BaseModel):
    id: str
    subject: str
    sender: str
    snippet: str
    full_payload: dict


class GmailClient:
    def __init__(self, credentials_path):
        self.credentials_path = credentials_path
        self.service = self._authenticate()

    def _authenticate(self):
        creds = None
        token_path = (
            "token.pickle"  # This should ideally be in a secure, non-versioned location
        )

        if os.path.exists(token_path):
            with open(token_path, "rb") as token:
                creds = pickle.load(token)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES
                )
                creds = flow.run_local_server(port=0)
            with open(token_path, "wb") as token:
                pickle.dump(creds, token)

        return build("gmail", "v1", credentials=creds)

    def get_latest_emails(self, num_emails=5):
        # Placeholder for fetching emails
        print(f"Fetching {num_emails} latest emails from Gmail...")
        results = (
            self.service.users()
            .messages()
            .list(userId="me", labelIds=["INBOX"], maxResults=num_emails)
            .execute()
        )
        messages = results.get("messages", [])

        emails = []
        if not messages:
            print("No messages found.")
        else:
            for message in messages:
                msg = (
                    self.service.users()
                    .messages()
                    .get(userId="me", id=message["id"], format="full")
                    .execute()
                )
                # Extract relevant parts of the email
                payload = msg["payload"]
                headers = payload["headers"]

                subject = next(
                    header["value"] for header in headers if header["name"] == "Subject"
                )
                sender = next(
                    header["value"] for header in headers if header["name"] == "From"
                )

                # For simplicity, let's just get the snippet
                snippet = msg.get("snippet", "")

                emails.append(
                    Email(
                        id=message["id"],
                        subject=subject,
                        sender=sender,
                        snippet=snippet,
                        full_payload=msg,  # Keep full payload for later processing if needed
                    )
                )
        return emails


if __name__ == "__main__":
    # This part is for testing the GmailClient independently
    # You would need a credentials.json file in the root directory for this to work
    # and run `python -m src.tpp.gmail_client`

    # Create a dummy credentials.json for testing if it doesn't exist
    root = Path(__file__).parents[2]

    if not (root / "credentials.json").exists():
        print("Please provide a 'credentials.json' file for Gmail API authentication.")
        print("You can download it from Google Cloud Console.")
        print("Exiting for now.")
    else:
        print("Gmail Client Test:")
        client = GmailClient("credentials.json")
        emails = client.get_latest_emails(num_emails=2)
        for email in emails:
            print(f"ID: {email.id}")
            print(f"From: {email.sender}")
            print(f"Subject: {email.subject}")
            print(f"Snippet: {email.snippet[:100]}...")
            print(f"payload: {str(email.full_payload)[:100]}...")
            print("-" * 20)
