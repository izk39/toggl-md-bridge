import json
from base64 import b64encode
from datetime import date, datetime, timedelta

import requests

today = date.today().strftime("%Y-%m-%d")
yesterday = (date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
tomorrow = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")


def import_tasks(start_date=None, end_date=None):
    if start_date is None and end_date is None:
        data = requests.get(
            "https://api.track.toggl.com/api/v9/me/time_entries",
            headers={
                "content-type": "application/json",
                "Authorization": "Basic %s"
                % b64encode(b"123a6ad1d99176f8b59c3b3bdd5379ed:api_token").decode(
                    "ascii"
                ),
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
            headers={
                "content-type": "application/json",
                "Authorization": "Basic %s"
                % b64encode(b"123a6ad1d99176f8b59c3b3bdd5379ed:api_token").decode(
                    "ascii"
                ),
            },
        )

    with open("time_entries.json", "w") as f:
        json.dump(data.json(), f)
        print("Time Entries registrados en time_entries.json")
