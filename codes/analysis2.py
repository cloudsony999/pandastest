import pandas as pd
#dictionary of lists converted to data frame by pandas....
empdata={
    "empid":[1,2,3,4],
    "empname":['a','b','c','d'],
    "salary":[1000,2000,3000,4000],
    "location":['kol','del','pun','hyd']
}


df=pd.DataFrame(empdata,columns=['empid','empname','salary','location'])

print(df)


#loc() => locate() data using column labels
print('-'*30)
df1=df.loc[:,['empname','salary']]
print(df1)
print('-'*30)

#iloc() => locate() data using column index

df2=df.iloc[:3,[0,2,3]]
print(df2)
print('-'*30)

