import pandas as pd
df=pd.read_csv(r"C:\Users\HP\Desktop\python\1.csv")
#how to calculate or check duplicate values
print(df.duplicated().sum())
df.drop_duplicates(inplace=True)
print(df)
print(df.duplicated())