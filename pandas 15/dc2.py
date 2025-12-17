import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Desktop\python\1.csv")
print(df)
df['salary'].fillna(df['salary'].mean(),inplace=True)
print(df.isnull().sum())
print(df)