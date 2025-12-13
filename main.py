import json
import string
from datetime import date, datetime
from time import process_time

import pandas as pd

from tests import data
from toggl_import import import_tasks, today, tomorrow, yesterday


def project_id_set(id):
    # Returns the corresponding project name for the given id
    with open("projectid_name.json", "r") as f:
        ids = json.load(f)

    pass


def process_time_entries(dt=None):
    day = today
    if isinstance(dt, datetime):
        print(f"processing tasks on {dt}")
        day = dt
    elif isinstance(dt, str):
        try:
            day = date.fromisoformat(dt)
            print(f"processing tasks on {dt} ")
        except:
            print("date was invalid, using today as reference point")

    time_entries = pd.DataFrame(pd.read_json("time_entries.json"))
    to_keep = ["description", "start", "duration", "project_id"]
    time_entries = time_entries[to_keep]
    time_entries["project_id"] = time_entries["project_id"].astype("Int64").astype(str)
    time_entries["start"] = pd.to_datetime(time_entries["start"]).dt.date
    time_entries["duration"] = time_entries["duration"].floordiv(60)
    entries = time_entries[time_entries["start"] == day]
    print(entries, entries.dtypes)


test = process_time_entries("2025-10-30")
with open("projectid_name.json", "r") as f:
    ids = json.load(f)
print(ids)
print(test)
