import json

from tpp.gemini_client import GeminiClient
from tpp.gmail_client import GmailClient
from tpp.notion_access import NotionClient
from tpp.setting import settings


def main():
    print("Hackathon Prototype: Gmail x Gemini x Notion")

    # --- Configuration ---
    print(f"Gmail Credentials: {settings.GMAIL_CREDENTIALS}")
    print(
        f"Gemini API Key: {'*' * len(settings.GEMINI_API_KEY) if settings.GEMINI_API_KEY else 'Not Set'}"
    )
    print(
        f"Notion API Key: {'*' * len(settings.NOTION_API_KEY) if settings.NOTION_API_KEY else 'Not Set'}"
    )
    print(f"Notion Database ID: {settings.NOTION_DATABASE_ID}")

    # --- Client Integrations ---
    print("\n--- Initializing Clients ---")
    try:
        gmail_client = GmailClient(settings.GMAIL_CREDENTIALS)
        gemini_client = GeminiClient(settings.GEMINI_API_KEY)
        notion_client = NotionClient(
            settings.NOTION_API_KEY, settings.NOTION_DATABASE_ID
        )
        print("Clients initialized successfully.")
    except Exception as e:
        print(f"Error initializing clients: {e}")
        return

    # --- Main Logic ---
    print("\n--- Starting Main Logic ---")
    print("1. Fetching latest emails from Gmail...")
    emails = gmail_client.get_latest_emails(num_emails=5)

    if not emails:
        print("No new emails to process.")
        return

    for email in emails:
        print(
            f"\nProcessing email from: {email['sender']} with subject: {email['subject']}"
        )

        # For Gemini analysis, we'll use the snippet for brevity, but full_payload is available
        email_content_for_analysis = f"Subject: {email['subject']}\nFrom: {email['sender']}\nSnippet: {email['snippet']}"

        print("2. Analyzing email with Gemini...")
        gemini_analysis_raw = gemini_client.analyze_email(email_content_for_analysis)

        if gemini_analysis_raw:
            try:
                # Clean up the raw response to make it valid JSON
                clean_json_str = (
                    gemini_analysis_raw.strip().replace("`", "").replace("json", "")
                )
                gemini_analysis = json.loads(clean_json_str)
                print(f"Gemini Analysis: {gemini_analysis}")

                classification = gemini_analysis.get("classification")
                summary = gemini_analysis.get("summary")

                if classification == "新規タスク":
                    print("3. Creating new task in Notion...")
                    notion_client.create_task(summary, ["新規"])
                elif classification == "既存タスクへの返信":
                    keywords = gemini_analysis.get("keywords_for_reply", [])
                    print("3. Updating existing task in Notion...")
                    notion_client.update_task_for_reply(
                        summary, keywords, email_content_for_analysis
                    )
                else:
                    print(
                        f"Unknown classification: {classification}. Skipping Notion update."
                    )

            except json.JSONDecodeError as e:
                print(
                    f"Error decoding Gemini analysis JSON: {gemini_analysis_raw} - Error: {e}"
                )
            except Exception as e:
                print(f"Error processing Gemini analysis or Notion update: {e}")
        else:
            print("Gemini analysis failed or returned no content.")

    print("\nFlow complete.")


if __name__ == "__main__":
    main()
