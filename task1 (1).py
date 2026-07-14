import pandas as pd

df= pd.read_csv("netflix_reviews.csv")

print("Original data")
print(df.info())

df = df.drop_duplicates()

df = df.dropna()

df.columns = df.columns.str.lower().str.replace(" ","_")

df.to_csv("Reviews_cleaned.csv",index=False)

print("Data cleaning completed successfully!")
df_small=df.head(10000)
df_small.to_csv("reviews_cleaned_sample.csv",index = False)
print("sample file created successfully!")
