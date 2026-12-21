import pandas as pd 

# data = {
#     "Name":["Madhav","Vishakha","LAlita","Rishabh"],
#     "Age":[22,33,44,55],
#     "Salary":[10000,20000,30000,40000]
# }

# df=pd.DataFrame(data)
# #print(df)
# #print(df.head()) # first 5 rows
# #print(df.head(2)) # first 2 rows 

# #print(df.tail(2)) #last 2 rows

# ##print(df.shape) # shape of the dataframe

# #print(df.columns) #column names of the dataframe 

# df.rename(columns = {"Salary":"Monthly_salary"} , inplace = True) # rename the columns 

# #print(df)

# #print(df.info()) #information about the dataframe

# #print(df.describe()) #statistical summary of the dataframe



# df.to_csv("data.csv", index=False)
# load_df= pd.read_csv("data.csv")

# print(load_df)
# print()

# print((df[["Name","Monthly_salary"]]))
# print()
# #select rows index name based selection

# print(df.loc[df.Name=="Madhav"])

# print()
# #select rows index name & salary based selection

# print(df.loc[(df.Name=="Madhav") & (df.Monthly_salary>=5000)])
# print()
# print(df.iloc[0:2])
# print()
# print(df.loc[0:2])



# #filter dataframe 

# print(df[(df["Age"] >= 44) & (df["Monthly_salary"] >= 30000)])

# print(df.where(df["Age"]>=44,other="Not Found"))

# #add new column

# df["Team"]=['CEO','HR','CTO','DA']

# print(df)

# df["Bonus"] =df["Monthly_salary"]*0.2

# print(df)

# df.loc[len(df)]= ["ABC",66,21000,"IT",2000]

# print(len(df))

# df.loc[0,"Monthly_salary"]=90000

# print(df)


# df.loc[df.Name=="Madhav","Monthly_salary"]=95000

# print(df)

# df = df.drop(df[df.Name == "ABC"].index)

# print(df)

# df.drop("Bonus",axis=1, inplace=True)

# print(df)

# df=df.sort_values("Monthly_salary",ascending= False)
# print(df)

# df['DOJ'] = ["2024-01-01","2024-01-04","2024-03-15","2024-03-03"]

# print(df)

# df['DOJ']=pd.to_datetime(df['DOJ'])
# print(df['DOJ'].dtype)

# df1=df




df = pd.read_csv("customer_shopping_behavior.csv")