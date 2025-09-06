import pandas as pd
'''
Data Frame = Think it like an Excel Spreadsheet or a SQL Table --->
it has rows and columns and it helps to manipulate Structured Data easily
'''

data=pd.DataFrame(
    {
        "Name":['Ankita','Monalisa','Ishika','Chumki','David','Marks','Julie','kip'],
        "Address":['kolkata','kolkata','noida','Delhi','kolkata','chennai','pune','kochi'],
        "Marks":[95,91,83,92,88,77,99,76]
    }
)

print(data)
print('-'*50)
print(data.head(2))
print('-'*50)

print(data.tail(3))
print('-'*50)

print(data['Name'])
print('-'*50)
print(data['Marks'])

print('-'*50)

print(data[['Name','Address']])
print('-'*50)
k=data[['Name','Address']]
print(k)

print('-'*50)

print(data.shape)
print('-'*50)
print(data.size)
print('-'*50)
print(data.info())
print('-'*50)
print(data.describe())
print('-'*50)

print(data.loc[[0,2]])

print('-'*50)

print(data.iloc[:2])

print('-'*50)

highscore=data[data['Marks']>90]
print(highscore)

print('-'*50)

highscoreandAddress=data[(data['Marks']>90) & (data['Address']=='kolkata')]
print(highscoreandAddress)

print('-'*50)

highscoreorAddress=data[(data['Marks']>90) | (data['Address']=='kolkata')]
print(highscoreorAddress)

print('-'*50)

sorted_data=data.sort_values(by=['Marks'],ascending=False)
print(sorted_data)
print('-'*50)
print(sorted_data)
print('-'*50)

print(data.describe())

print('-'*50)
# Assign a grade A if marks>95 else assign grade B

data['Grade']=["A" if m >=90 else "B" for m in data['Marks']]
print(data)

print('-'*50)

data.drop('Grade',axis=1,inplace=True)
print(data)

print('-'*50)

# Merging Data Frame = similar to join multiple SQL tables

d1=pd.DataFrame(
    {
    "name":['a','b','c'],
    "age":[22,31,33],
    "address":['kolkata','pune','noida']
    }
)
d2=pd.DataFrame(
    {
    "name":['a','b','c'],
    "marks":[72,81,93],
    "project":['java','ai','ml']
    }
)

print(d1)
print(d2)

print('-'*50)
mg=pd.merge(d1,d2,on='name')
print(mg)

'''
Missing Data is very common when working with read world data.
'''


print('-'*50)



data2=pd.DataFrame(
    {
        "Name":['Ankita','Monalisa','Ishika',None,'David','Marks','Julie','kip'],
        "Address":['kolkata','kolkata',None,'Delhi','kolkata',None,'pune',None],
        "Marks":[95,None,83,92,None,77,99,76]
    }
)


print(data2)

print('-'*50)

print(data2.isna())

print('-'*50)

print(data2.isna().sum())

print('-'*50)

print(data2.isna().any())

print('-'*50)

print(data2.isna().all())



