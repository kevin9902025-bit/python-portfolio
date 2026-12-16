# 載入與檢視資料表內容
import pandas as pd

df = pd.read_csv("students.csv")
print(df.describe())
df.head(10)
math_scores = df["math"]
