import pandas as pd
from pathlib import Path

Path("data/processed").mkdir(parents=True, exist_ok=True)

df = pd.read_csv("data/raw/AirQualityUCI.csv", sep=",", decimal=".", na_values=-200)
df = df.dropna(axis=1, how="all").dropna(how="all").copy()

dt_str = df["Date"].astype(str).str.strip() + " " + df["Time"].astype(str).str.strip()
df["dt"] = pd.to_datetime(dt_str, format="%m/%d/%Y %H:%M:%S")
df = df.dropna(subset=["dt"]).sort_values("dt").reset_index(drop=True)
df["t"] = (df["dt"] - df["dt"].iloc[0]).dt.total_seconds() / 3600.0

df.to_csv("data/processed/air_quality_clean.csv", index=False)

