import pandas as pd
from datetime import datetime
import os

FILE = "attendance.csv"

def mark_attendance(name, action, status="Success"):
    now = datetime.now()

    row = {
        "Name": name,
        "Action": action,
        "Status": status,
        "Time": now.strftime("%H:%M:%S"),
        "Date": now.strftime("%Y-%m-%d")
    }

    new_row = pd.DataFrame([row])

    if os.path.exists(FILE):
        df = pd.read_csv(FILE)
        df = pd.concat([df, new_row], ignore_index=True)
    else:
        df = new_row

    df.to_csv(FILE, index=False)
