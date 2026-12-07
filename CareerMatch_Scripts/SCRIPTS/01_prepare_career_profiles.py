from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

# Locate raw data even if the DATA folder has a trailing space.
def find_file(name):
    matches = list(ROOT.rglob(name))
    if len(matches) != 1:
        raise ValueError(f"Expected one {name}; found {matches}")
    return matches[0]

occupations = pd.read_csv(find_file("occupation_data.csv"))
skills = pd.read_csv(find_file("essential_skills.csv"))
tasks = pd.read_csv(find_file("task_statements.csv"))
key = "O*NET-SOC Code"
# Select five skills ranked by importance and five core tasks.
top_skills = skills[skills["Scale ID"] == "IM"].sort_values("Data Value", ascending=False).groupby(key).head(5)
top_tasks = tasks[tasks["Task Type"] == "Core"].groupby(key).head(5)
skill_profiles = top_skills.groupby(key)["Element Name"].apply(lambda x: ", ".join(x.dropna().unique())).reset_index(name="Skills")
task_profiles = top_tasks.groupby(key)["Task"].apply(lambda x: " ".join(x.dropna().unique())).reset_index(name="Tasks")
# Preserve all occupations, including those with missing information.
profiles = occupations[[key,"Title","Description"]].merge(skill_profiles,on=key,how="left").merge(task_profiles,on=key,how="left").fillna("")
profiles["Career_Profile"] = "Occupation: " + profiles.Title + ". Description: " + profiles.Description + ". Skills: " + profiles.Skills + ". Tasks: " + profiles.Tasks
assert profiles[key].is_unique
profiles.to_csv(OUTPUT / "career_profiles_cs3.csv",index=False)
print("Career profiles:", profiles.shape)
print("Missing skills:", profiles.Skills.eq("").sum())
print("Missing core tasks:", profiles.Tasks.eq("").sum())
