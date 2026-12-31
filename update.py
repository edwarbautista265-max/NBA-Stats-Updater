import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

SHEET_ID = "1WQZBL_6ItTzycXtDOW4yFfh5KdlFcuptYVwuAnUNymw"

def get_stats():
    url = "https://www.basketball-reference.com/leagues/NBA_2027.html"
    tables = pd.read_html(url)
    for t in tables:
        cols = [str(c) for c in t.columns]
        if any("ORtg" in c or "Off Rtg" in c for c in cols):
            return t
    return None

scopes = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("creds.json", scopes=scopes)
client = gspread.authorize(creds)
sheet = client.open_by_key(SHEET_ID).sheet1

df = get_stats()
if df is not None:
    # Clean column names if needed
    df.columns = [str(c).strip() for c in df.columns]
    df["Updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    sheet.clear()
    sheet.update([df.columns.tolist()] + df.fillna("").values.tolist())
    print("Sheet updated successfully")
else:
    print("Could not find stats table")
