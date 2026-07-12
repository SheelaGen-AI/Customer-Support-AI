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

    sheet = client.open("AI Customer Support Logs").sheet1

    sheet.append_row([
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        question,
        answer,
        "AI Customer Support Bot"
    ])

    print("Saved to Google Sheet successfully!")