import pandas as pd
import openpyxl
data = pd.read_json(r"C:\Users\HP\Desktop\python\1.json")
print(data)
print(data.info())
print(data.describe())
print(data['area'].isnull().sum())