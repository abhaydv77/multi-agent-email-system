import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

AIRTABLE_API_TOKEN = os.getenv("AIRTABLE_API_TOKEN")
AIRTABLE_BASE_ID   = os.getenv("AIRTABLE_BASE_ID")

HEADERS = {
    "Authorization": f"Bearer {AIRTABLE_API_TOKEN}",
    "Content-Type": "application/json",
}

def _save_record(table_name: str, fields: dict):
    url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{table_name}"
    payload = {"fields": fields}
    response = requests.post(url, json=payload, headers=HEADERS)
    if response.status_code == 200:
        print(f"✅ Saved to Airtable [{table_name}]")
        return response.json()
    else:
        print(f"❌ Airtable error: {response.status_code} - {response.text}")
        return None

def save_cv(cv_data: dict, raw_email: str):
    print(f"🔍 cv_data received: {cv_data}") 
    fields = {
        "Name":       cv_data.get("name", "Unknown"),
        "Email":      cv_data.get("email", ""),
        "Skills":     cv_data.get("skills", ""),
        "Experience": cv_data.get("experience", ""),
        "Raw Email":  raw_email,
        "Created At": datetime.now().strftime("%Y-%m-%d"),
    }
    return _save_record(os.getenv("AIRTABLE_CVS_TABLE", "CVs"), fields)

def save_complaint(complaint_data: dict, raw_email: str):
    # Urgency capitalize karo — Low/Medium/High
    urgency_raw = complaint_data.get("urgency", "Medium")
    urgency = urgency_raw.strip().capitalize() 

    fields = {
        "Customer Name": complaint_data.get("customer_name", "Unknown"),
        "Issue":         complaint_data.get("issue", ""),
        "Urgency":       urgency,
        "Raw Email":     raw_email,
        "Created At":    datetime.now().strftime("%Y-%m-%d"),
    }
    return _save_record(os.getenv("AIRTABLE_COMPLAINTS_TABLE", "Complaints"), fields)


def save_idea(idea_data: dict, raw_email: str):
    print(f"🔍 idea_data received: {idea_data}")  # ← yeh add karo
    fields = {
        "Title":       idea_data.get("title", "Untitled Idea"),
        "Description": idea_data.get("description", ""),
        "Potential":   idea_data.get("potential", "Medium"),
        "Raw Email":   raw_email,
        "Created At":  datetime.now().strftime("%Y-%m-%d"),
    }
    return _save_record(os.getenv("AIRTABLE_IDEAS_TABLE", "Ideas"), fields)
    