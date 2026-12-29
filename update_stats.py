import pandas as pd
import requests
from datetime import datetime

def get_team_stats():
    url = "https://www.basketball-reference.com/leagues/NBA_2027.html"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    tables = pd.read_html(response.text)
    
    for table in tables:
        if "Off Rtg" in table.columns or "ORtg" in table.columns:
            return table
    return None

df = get_team_stats()
if df is not None:
    df["Updated"] = datetime.now().strftime("%Y-%m-%d")
    df.to_csv("team_stats.csv", index=False)
    print("Stats updated")
else:
    print("Failed to find table")
