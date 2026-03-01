import pandas as pd
from glob import glob

df_purchases = pd.read_excel("udemy_purchases.xlsx")
docker_file = glob("courses-list_*.xlsx")[0]
df_courses = pd.read_excel(docker_file)

# URL normalisieren - www. entfernen und lowercase
df_courses["Url"] = df_courses["Url"].str.lower().str.replace("https://udemy.com", "https://www.udemy.com").str.rstrip("/")
df_purchases["url"] = df_purchases["url"].str.lower().str.rstrip("/")

# Zusammenführen
df_merged = pd.merge(df_purchases, df_courses, left_on="url", right_on="Url", how="left")

# Speichern
df_merged.to_excel("udemy_complete.xlsx", index=False)
print(f"Fertig! {len(df_merged)} Kurse in udemy_complete.xlsx")
print(df_merged.head(3))