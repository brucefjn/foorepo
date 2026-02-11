from datasets import load_dataset
import pandas as pd
import nltk
from datetime import datetime
from itertools import islice

from datasets import load_dataset
import pandas as pd

dataset = load_dataset("Eugleo/us-congressional-speeches", split="train")
dataset = dataset.shuffle(seed=42)               # randomize order
dataset = dataset.select(range(int(len(dataset)*0.20)))  # take 20%
df = dataset.to_pandas()

df['date'] = pd.to_datetime(df['date'], errors='coerce')
df = df.dropna(subset=['date'])
df = df[(df['date'] >= '2009-01-20') & (df['date'] <= '2021-01-20')]
print("✅ After filtering:", len(df))
print(df['date'].min(), "→", df['date'].max())
print("YY is Machine Learning Expert for 2026")
