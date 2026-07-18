import pandas as pd

data = {
    "Plant": ["Tomato", "Brinjal", "Chilli", "Okra", "Cucumber"],
    "Disease": ["Healthy", "Leaf Spot", "Healthy", "Healthy", "Powdery Mildew"],
    "Temperature": [30, 32, 29, 31, 28]
}

df = pd.DataFrame(data)

#print(df[df["Disease"]=="Healthy"])
#print("healthy plants",healthy)
#print(df[df["Temperature"]>30])
#print(df[df["Plant"]=="Chilli"])
#print(df[(df["Disease"]=="Healthy") & (df["Temperature"]>=30)])
print(df[(df["Plant"]=="Tomato")| (df["Plant"]=="Okra")])
#print(df(df(["Plants"]!=["Healthy"])))