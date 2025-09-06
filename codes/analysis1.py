import pandas as pd
#list of tuples converted to data frame by pandas....
empdata=[
    (10,'Ankita',30000,'delhi'),
    (20,'Amitava',20000,'pune'),
    (30,'Anubav',35000,'chennai'),
    (40,'Masuma',37000,'kanpur'),
    (50,'Ishika',60000,'kashmir')
]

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

