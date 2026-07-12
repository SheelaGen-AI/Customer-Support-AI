import gspread
import streamlit as st
from google.oauth2.service_account import Credentials


# ==========================================================
# Google Authentication
# ==========================================================

@st.cache_resource
def get_sheet():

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

    return sheet


# ==========================================================
# Read Complete Google Sheet
# Used by Downloads
# ==========================================================

def read_google_sheet():

    sheet = get_sheet()

    data = sheet.get_all_values()

    if len(data) > 1:

        return data[1:]

    return []


# ==========================================================
# Read Recent Conversations
# Used by Chat History
# ==========================================================

@st.cache_data(ttl=60)
def read_recent_history(limit=10):

    sheet = get_sheet()

    data = sheet.get_all_values()

    if len(data) <= 1:

        return []

    records = data[1:]

    records.reverse()

    return records[:limit]