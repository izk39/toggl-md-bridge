import json
from base64 import b64encode
from datetime import date, datetime, timedelta
import os
from dotenv import load_dotenv
import requests

load_dotenv()
API_TOKEN = os.getenv("TOGGL_API_TOKEN")
WORKSPACE_ID = os.getenv("WORKSPACE_ID")
PATH = os.getenv("FILES_PATH")

today = date.today().strftime("%Y-%m-%d")
yesterday = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
tomorrow = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")


def import_tasks(start_date=None, end_date=None):
    if start_date is None and end_date is None:
        data = requests.get(
            "https://api.track.toggl.com/api/v9/me/time_entries",
            auth=(API_TOKEN,"api_token"),
            headers={
                "content-type": "application/json"
            },
        )

    if start_date is not None and end_date is not None:
        try:
            datetime.strptime(start_date, "%Y-%m-%d")
            datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("incorrect date format, use YYYY-MM-DD")
        data = requests.get(
            f"https://api.track.toggl.com/api/v9/me/time_entries?start_date={start_date}&end_date={end_date}",
        auth=(API_TOKEN,"api_token"),
        headers={"content-type": "application/json"}
        )

    with open("time_entries.json", "w", encoding="utf-8") as f:
        json.dump(data.json(), f, ensure_ascii=False)
        print("Time Entries registrados en time_entries.json")

def import_projects():
    data = requests.get(
        f"https://api.track.toggl.com/api/v9/workspaces/{WORKSPACE_ID}/projects",
        auth=(API_TOKEN,"api_token"),
        headers={"content-type": "application/json"})
    with open("project_ids.json","w",encoding="utf-8") as f:
        json.dump(data.json(),f,ensure_ascii=False)
        print("Project Id's registered on project_ids.json")



