from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

# Five fictional profiles supplied for the case study.
users = pd.DataFrame([
("Student_01","Technology, programming, statistics","Python, problem solving, data analysis","Completed coding projects and analyzed datasets."),
("Student_02","Healthcare, biology, human health","Communication, scientific research, attention to detail","Volunteered at a hospital and completed biology coursework."),
("Student_03","Visual arts, design, photography","Creativity, graphic design, visual communication","Created digital artwork and designed promotional materials."),
("Student_04","Business, finance, economics","Financial analysis, mathematics, leadership","Participated in a business club and managed project budgets."),
("Student_05","Social justice, public policy, community development","Writing, research, communication, public speaking","Volunteered with community organizations and conducted social science research.")],columns=["User_ID","Interests","Skills","Experience"])
users["User_Profile"] = "Interests: " + users.Interests + ". Skills: " + users.Skills + ". Experience: " + users.Experience
folder = ROOT / "USER_DATA"
folder.mkdir(exist_ok=True)
assert users.User_ID.is_unique
users.to_csv(folder / "example_user_profiles.csv",index=False)
print("User profiles:",len(users))
