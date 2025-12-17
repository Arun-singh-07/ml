import pandas as pd
df=pd.read_csv()
print(df.dtypes)
df['salary'].fillna(df['salary'].mean(),inplace=True)
df['salary']=df['salary'].astype(int)
df['dataofjoining']=pd.to_datetime(df['dataofjoining'])
print(df.dtypes)