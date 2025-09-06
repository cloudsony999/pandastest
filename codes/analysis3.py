import pandas as pd

df=pd.read_csv("emprecords.csv")

print(df)

print(df.shape)

r,c=df.shape

print(f"the dataset contains {r} records and {c} columns")

print(df.head(2))
print('-'*40)
print(df.tail(3))

print('-'*40)

print(df[1:3])
print('-'*40)
print(df[0::2])

print('-'*40)

print(list(df.columns))

print('-'*40)

print(df.ename)
print('-'*40)

print(df['sal'])

print('-'*40)


print(df[['ename','location','sal']])

print('-'*40)

print(df['sal'].max(),'  ',df['sal'].min())
print('-'*40)

print(df.describe())

#PERFORMING QUERY IN DATA SET...

print(df[df['sal']<25000])
print('-'*40)

print(df[['ename','sal']][df.sal<40000])

print('-'*40)



print(df[df['sal']==df['sal'].max()])
print('-'*40)

print(df)

#Setting a column as index

df1=df.set_index('empid')


print(df1)

print('-'*40)

print(df)

df.set_index('empid',inplace=True)

print(df)

print('-'*40)

df.reset_index(inplace=True)

print(df)
print('-'*40)

df_sorted=df.sort_values('sal',ascending=True)

print(df_sorted)
print('-'*40)










