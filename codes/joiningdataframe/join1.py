import pandas as pd

players1=pd.DataFrame(
    {'name':['dravid','kohli','kambli'],
     'age':[34,32,33]
     }
)

players2=pd.DataFrame(
    {'name':['dravid','kohli','singh'],
     'sal':[30000,70000,35000]
     }
)

print(players1)
print('-'*40)
print(players2)
print('-'*40)

j1=pd.merge(players1,players2,on='name',how='inner')
print(j1)
print('-'*40)

j2=pd.merge(players1,players2,on='name',how='left')
print(j2)
print('-'*40)
j3=pd.merge(players1,players2,on='name',how='right')
print(j3)
print('-'*40)

j4=pd.merge(players1,players2,on='name',how='outer')

j5=j4.fillna({'sal':'salary is Missing','age':'Age is Unknown'})
print(j5)
print('-'*40)

