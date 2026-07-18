import pandas as pd
df=pd.read_csv("plants.csv")
print(df)
print(df.head())
print(df.tail(2))
print(df.info())
print(df.columns)
print(df.describe())
print(df.shape)