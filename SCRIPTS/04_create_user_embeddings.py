from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

from sentence_transformers import SentenceTransformer
# Use the same model as the career embeddings.
users = pd.read_csv(ROOT / "USER_DATA/example_user_profiles.csv")
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(users.User_Profile.tolist(),batch_size=32,show_progress_bar=True,convert_to_numpy=True,normalize_embeddings=True)
assert embeddings.shape == (len(users),384) and np.isfinite(embeddings).all()
np.save(OUTPUT / "user_embeddings.npy",embeddings)
print("User embeddings:",embeddings.shape)
