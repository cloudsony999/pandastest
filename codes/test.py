import pandas as pd
print("pandas installed....",pd.__version__)
'''
A Series is like a single column of data.
Its a One-dimention labelled array that can hole any data -> int string float etc.
'''
l=[71,82,63,84,75,66,77,88,99]
marks=pd.Series(l)
print(marks)
print('-'*60)
marksWithName=pd.Series(l,index=['Simika','Amitava','Asit','Sandip','Swapnil','Grace','Isika','Monalisa','Munsi'])
print(marksWithName)
print('-'*60)
print(marksWithName+10)
print('-'*60)
print("Average Marks",marksWithName.mean())
print('-'*60)
print("Total Marks",marksWithName.sum())
print('-'*60)
print("max",marksWithName.max(),"min",marksWithName.min())

print('-'*60)

dictmarks={
    "masuma":92,
    "ishika":91,
    "chumki":100,
    "anubav":99
}
print(dictmarks)

# convert dictionary to pandas
print('-'*60)
dictval=pd.Series(dictmarks)
print(dictval)
print('-'*60)
print("marks of munsi is ",dictval['anubav'])

print('-'*60)

fruits=['apple','banana','mango','peach','orange']
print(fruits)
fr=pd.Series(fruits)

print(fr)

print('-'*60)
print(fr[0])
print('-'*60)
salaries=pd.Series([20000,34000,60000,52000],index=['amitava','simika','isika','chumki'])
print(salaries)

print('-'*60)
# filtering in Series....
print(salaries[salaries>50000])

