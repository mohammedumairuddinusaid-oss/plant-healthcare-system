import pandas as pd
import numpy as np

data = {
    "Plant": ["Tomato", "Brinjal", "Chilli", "Okra"],
    "Temperature": [30, np.nan, 29, np.nan]
}

df = pd.DataFrame(data)
print("The data :",df)
print("Null value:",df.isnull())
print("total null values:",df.isnull().sum())
removed_data=df.dropna()

print(removed_data)
mean_temp=df["Temperature"].mean()
df["Temperature"] =df["Temperature"].fillna(mean_temp)
print(df)