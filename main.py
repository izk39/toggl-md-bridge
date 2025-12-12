import json
from datetime import date, datetime
from time import process_time

import pandas as pd

from tests import data
from toggl_import import import_tasks, today


def project_id_set(id):
    # Returns the corresponding project name for the given id
    pass


def process_time_entries(date=None):
    time_entries = pd.DataFrame(pd.read_json("time_entries.json"))
    to_keep = ["description", "start", "duration", "project_id"]
    time_entries = time_entries[to_keep]
    time_entries["project_id"] = time_entries["project_id"].astype("Int64").astype(str)
    time_entries["start"] = pd.to_datetime(time_entries["start"]).dt.date
    time_entries["duration"] = time_entries["duration"].floordiv(60)
    print(time_entries[time_entries["start"] == today])
    return time_entries


test = process_time_entries()
print(test)
