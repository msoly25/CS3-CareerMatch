from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

from sklearn.metrics.pairwise import cosine_similarity
profiles = pd.read_csv(OUTPUT / "career_profiles_cs3.csv")
users = pd.read_csv(ROOT / "USER_DATA/example_user_profiles.csv")
career_embeddings = np.load(OUTPUT / "career_embeddings.npy")
user_embeddings = np.load(OUTPUT / "user_embeddings.npy")
assert len(profiles)==len(career_embeddings) and len(users)==len(user_embeddings)
# Rank all careers by cosine similarity for each user.
scores = cosine_similarity(user_embeddings,career_embeddings)
rows=[]
for i,user in users.iterrows():
    for rank,idx in enumerate(np.argsort(scores[i])[::-1][:5],1):
        rows.append({"User_ID":user.User_ID,"Rank":rank,"O*NET-SOC Code":profiles.iloc[idx]["O*NET-SOC Code"],"Career":profiles.iloc[idx].Title,"Similarity_Score":float(scores[i,idx])})
results=pd.DataFrame(rows)
assert len(results)==5*len(users)
results.to_csv(OUTPUT / "career_recommendations.csv",index=False)
print(results.to_string(index=False))
