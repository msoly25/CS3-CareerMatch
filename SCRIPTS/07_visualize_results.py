from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "OUTPUT"
OUTPUT.mkdir(exist_ok=True)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# Combine the five provided profiles and the original profile results.
results=pd.concat([pd.read_csv(OUTPUT / "career_recommendations.csv"),pd.read_csv(OUTPUT / "original_user_recommendations.csv")],ignore_index=True)
results.to_csv(OUTPUT / "all_career_recommendations.csv",index=False)
folder=OUTPUT / "Visualizations"
folder.mkdir(exist_ok=True)
for user_id,group in results.groupby("User_ID"):
    group=group.sort_values("Rank",ascending=False)
    fig,ax=plt.subplots(figsize=(11,5))
    bars=ax.barh(group.Career,group.Similarity_Score,color="steelblue")
    ax.set(title=f"Top 5 Career Recommendations: {user_id}",xlabel="Cosine Similarity Score",ylabel="Recommended Career",xlim=(min(0,group.Similarity_Score.min()-.05),1))
    for bar in bars:
        score=bar.get_width()
        ax.text(score+.01,bar.get_y()+bar.get_height()/2,f"{score:.3f}",va="center")
    fig.tight_layout()
    fig.savefig(folder / f"{user_id}_recommendations.png",dpi=300,bbox_inches="tight")
    plt.close(fig)
print("Total recommendations:",len(results))
print("Visualizations saved:",results.User_ID.nunique())
