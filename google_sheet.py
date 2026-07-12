import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime


def save_to_google_sheet(question, answer):

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    credentials = Credentials.from_service_account_file(
        "google_credentials.json",
        scopes=scopes
    )

    client = gspread.authorize(credentials)

    sheet = client.open(
        "AI Customer Support Logs"
    ).sheet1

    # ----------------------------------------------------------
    # Detect whether answer came from Knowledge Base or Web Search
    # ----------------------------------------------------------

    rag_used = "Yes"
    web_search_used = "No"
    source = "Knowledge Base"

    not_found_keywords = [
        "did not contain",
        "not found",
        "additional web research",
        "unable to find",
        "no relevant information"
    ]

    if any(
        keyword.lower() in answer.lower()
        for keyword in not_found_keywords
    ):

        source = "Web Search"
        rag_used = "No"
        web_search_used = "Yes"

    # ----------------------------------------------------------
    # Save Row
    # ----------------------------------------------------------

    sheet.append_row([

        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        question,

        answer,

        source,

        rag_used,

        web_search_used

    ])

    print("✅ Saved to Google Sheet successfully!")