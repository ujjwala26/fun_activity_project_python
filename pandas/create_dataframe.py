import pandas as pd

#df = pd.DataFrame([11,22,33], columns=['col_name'])
#print(df,type(df))


data = {
    "Name":["Madhav","Vishakha","LAlita","Rishabh"],
    "Age":[22,33,44,55],
    "Salary":[10000,20000,30000,40000]
}

df=pd.DataFrame(data)
print(df)


