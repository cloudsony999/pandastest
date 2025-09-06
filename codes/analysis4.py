import pandas as pd

df=pd.read_csv("emprecords_missing.csv")

print(df)

# 100 ===> I don't know


df1=df.fillna(0)

print(df1)

df2=df.fillna({'ename':'Name is Missing','sal':0.0,'location':'Address is Unknown'})

print(df2)

df3=df.dropna()

print(df3)