import json
import string
from datetime import date, datetime
from time import process_time
from pathlib import Path 

import yaml
import pandas as pd
from raw_processing import process_projects, process_time_entries
from toggl_import import import_tasks, today, tomorrow, yesterday, import_projects, PATH 


#import_projects()
#import_tasks()
process_projects()

root = Path(PATH)
target = "2026-01-08"

file = next(root.rglob(f"{target}.md"), None)
if file is None: 
    raise f"File for {target} not found"

project_time = process_time_entries(target)
print(project_time)

def appender():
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

appender()


