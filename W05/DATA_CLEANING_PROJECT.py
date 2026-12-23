import pandas as pd

df = pd.read_csv("messy_students.csv")

df.info()

print(df.isna().sum())
print(df.duplicated().sum())
df = df.drop_duplicates()
# 2. 清理「姓名」欄位首尾空格
df["姓名"] = df["姓名"].str.strip()
# 3. 轉化「成績」欄位資料型態
df["成績"] = pd.to_numeric(df["成績"])
