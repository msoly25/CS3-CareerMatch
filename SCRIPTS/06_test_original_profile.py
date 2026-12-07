from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
# Replace these fictional example fields with your own original profile.
user={"User_ID":"Student_06","Interests":"International development, law, public policy","Skills":"Research, writing, communication, data analysis","Experience":"Conducted research on global development and volunteered with community organizations."}
user["User_Profile"]="Interests: "+user["Interests"]+". Skills: "+user["Skills"]+". Experience: "+user["Experience"]
profiles=pd.read_csv(OUTPUT / "career_profiles_cs3.csv")
embeddings=np.load(OUTPUT / "career_embeddings.npy")
assert len(profiles)==len(embeddings)
model=SentenceTransformer("all-MiniLM-L6-v2")
vector=model.encode([user["User_Profile"]],convert_to_numpy=True,normalize_embeddings=True)
scores=cosine_similarity(vector,embeddings)[0]
results=pd.DataFrame([{"User_ID":user["User_ID"],"Rank":rank,"O*NET-SOC Code":profiles.iloc[idx]["O*NET-SOC Code"],"Career":profiles.iloc[idx].Title,"Similarity_Score":float(scores[idx])} for rank,idx in enumerate(np.argsort(scores)[::-1][:5],1)])
results.to_csv(OUTPUT / "original_user_recommendations.csv",index=False)
pd.DataFrame([user]).to_csv(OUTPUT / "original_user_profile.csv",index=False)
print(results.to_string(index=False))
