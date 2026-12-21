import pandas as pd

import pandas as pd 
data = {
    "Name":["Madhav","Vishakha","LAlita","Rishabh"],
    "Age":[22,33,44,55],
    "Salary":[10000,20000,30000,40000]
}

df=pd.DataFrame(data)
#print(df)
#print(df.head()) # first 5 rows
#print(df.head(2)) # first 2 rows 

#print(df.tail(2)) #last 2 rows

#print(df.shape) # shape of the dataframe

#print(df.columns) #column names of the dataframe 

df.rename(columns = {"Salary":"Monthly_salary"} , inplace = True) # rename the columns 

print(df)

#print(df.info()) #information about the dataframe

#print(df.describe()) #statistical summary of the dataframe