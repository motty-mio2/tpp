# Prototype Setup and Run Instructions

To run the prototype, please follow these steps:

1.  **Gmail API Credentials (`credentials.json`):**
    *   Go to the Google Cloud Console: `https://console.cloud.google.com/`
    *   Create a new project or select an existing one.
    *   Enable the Gmail API for your project.
    *   Go to 'APIs & Services' -> 'Credentials'.
    *   Click 'CREATE CREDENTIALS' -> 'OAuth client ID'.
    *   Configure the OAuth consent screen if you haven't already.
    *   Choose 'Desktop app' as the application type and create the client ID.
    *   Download the `credentials.json` file and place it in the root directory of this project (`/home/user/Projects/tpp/`).

2.  **Update `.env` file:**
    *   Open the `.env` file in the root directory (`/home/user/Projects/tpp/.env`).
    *   Replace `your_gemini_api_key_here` with your actual Gemini API key. You can get this from Google AI Studio: `https://aistudio.google.com/app/apikey`
    *   Replace `your_mcp_api_key_here` with your MCP API key.
    *   Replace `your_notion_database_id_here` with the ID of your Notion database.

3.  **Resolve 'access_denied' (Error 403):**
    *   This error occurs because your Google Cloud project's OAuth consent screen is in 'testing' mode. In this mode, only explicitly added test users can grant access.
    *   **Go to the OAuth consent screen:**
        *   Open the Google Cloud Console: `https://console.cloud.google.com/apis/credentials/consent`
        *   Select the project you're using for this hackathon.
    *   **Add Test Users:**
        *   Under the 'Test users' section, click on '+ ADD USERS'.
        *   Enter the email address you are using to authenticate (the one that's currently blocked). You can add multiple email addresses if needed.
        *   Click 'SAVE'.

4.  **Run the application:**
    *   Execute the following command in your terminal from the project root directory (`/home/user/Projects/tpp/`):
        `./.venv/bin/python -m tpp.main`

The first time you run it after adding your test user, a browser window will open for Gmail authentication. Please follow the prompts to authorize the application.