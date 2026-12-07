from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

from sentence_transformers import SentenceTransformer
# Encode career profiles in their saved row order.
profiles = pd.read_csv(OUTPUT / "career_profiles_cs3.csv")
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(profiles.Career_Profile.tolist(),batch_size=32,show_progress_bar=True,convert_to_numpy=True,normalize_embeddings=True)
assert embeddings.shape == (len(profiles),384) and np.isfinite(embeddings).all()
np.save(OUTPUT / "career_embeddings.npy",embeddings)
print("Career embeddings:",embeddings.shape)
