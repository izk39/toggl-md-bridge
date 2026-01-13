import json
import string
from datetime import date, datetime
from time import process_time

import pandas as pd

from toggl_import import import_tasks, today, tomorrow, yesterday, import_projects

#All imported data will be processed with these functions.



def process_projects():
    projects=pd.DataFrame(pd.read_json("project_ids.json"))
    to_keep= ["id","name","active"]
    projects= projects[to_keep]
    mapping = projects.set_index("id")["name"].to_dict()
    with open("pid.json", "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)
    print("pid_map successfully written.")


def time_entry_tabler():
    time_entries = pd.DataFrame(pd.read_json("time_entries.json"))
    to_keep = ["description", "start", "duration", "project_id"]
    time_entries = time_entries[to_keep]
    time_entries["project_id"] = time_entries["project_id"].astype("Int64").astype(str)
    time_entries["start"] = pd.to_datetime(time_entries["start"],utc=True)
    time_entries["start"] = time_entries["start"].dt.tz_convert("America/Mexico_City")
    time_entries["start"] = time_entries["start"].dt.date
    time_entries["duration"] = time_entries["duration"].floordiv(60)
    with open("pid.json","r") as f:
        pid = json.load(f)
        project = []
        for i in time_entries["project_id"]:
            try:
                project.append(pid[i])
            except KeyError:
                project.append("No Project")
        time_entries["project_id"]=project

    def process_time_entries(dt):
        #prepares raw json data from toggl api to be worked with
        if isinstance(dt, datetime):
            print(f"processing tasks on {dt}")
            day = dt
        elif isinstance(dt, str):
            try:
                day = date.fromisoformat(dt)
                print(f"processing tasks on {dt} ")
            except:
                raise ValueError("date was invalid, use YYYY-MM-DD format")
        group = time_entries[time_entries["start"] == day].groupby('project_id')['duration'].sum().to_dict()
        print (group)
        return group


    return process_time_entries  

