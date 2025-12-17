import pandas as pd
df=pd.dataframe({
    "name":['akash','arun','kundan'],
    'age':[25,30,28]
})

df.drop('age',axis=1,inplace=True)
print(df)