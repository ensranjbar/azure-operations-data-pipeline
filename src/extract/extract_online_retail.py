import pandas as pd 

file_path="data/raw/external/online_retail.xlsx"
df=pd.read_excel(file_path)
print(df.head())


print("\nColumns: ")
print(df.columns)


print("\nDataset shape:")
print(df.shape)