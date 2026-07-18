import pandas as pd 
data={
    "plant":["Tomato",'Brinjal','Chilli'],
    "disease":["healthy","leaf spot","healthy",]}
print(data,type(data))
df=pd.DataFrame(data)
print(df)