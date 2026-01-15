import json
import string
from datetime import date, datetime, timedelta
from time import process_time
from pathlib import Path 
import sys

import yaml
import pandas as pd
from raw_processing import process_projects, time_entry_tabler
from toggl_import import import_tasks, today, tomorrow, yesterday, import_projects, PATH 


import_projects()
process_projects()

import_tasks()
dates = sys.argv 
root = Path(PATH)
target = sys.argv[1]

entry = time_entry_tabler()

def appender(target):
    file = next(root.rglob(f"{target}.md"), None)
    project_time = entry(target)
    if file is None: 
        raise FileNotFoundError (f"File for {target} not found")

    print(f"adding time spent per project on {target}")
    content = file.read_text(encoding="utf-8")
    if not content.startswith("---"):
        raise ValueError("No Frontmatter detected!")
    _, frontmatter, body = content.split("---",2)
    yml = yaml.safe_load(frontmatter) or {}
    for key in yml:
        if key in project_time:
            yml[key] = project_time[key]
    new_frontmatter = yaml.safe_dump(
        yml,
        allow_unicode=True,
        sort_keys=False
    )
    file.write_text(f"---\n{new_frontmatter}---\n{body}", encoding="utf-8")
    print(f"Time added successfully on {file}")

def range_append(start_date, end_date):
    #given 2 dates with appropriate format it creates a list of all dates within and calls appender() on each of them.
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("The Date Format must be YYYY-MM-DD")
    if start > end: 
        raise ValueEror("Invalid range")
    date_range = [(start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range((end-start).days+1)]
    print(f"Executing range append on all days between {start_date} and {end_date}")
    for date in date_range:
        try:
            appender(date)
        except FileNotFoundError:
            print(f"There's no file for {date}")
            continue 
        except ValueError:
            print(f"the file for {date} doesn't contain frontmatter or is not being properly detected")
            continue




range_append(sys.argv[1],sys.argv[2])



