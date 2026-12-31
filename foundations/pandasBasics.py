import pandas as pd

myList = []

mydict = {"name": "Bharathi", 'age': 30}

print(mydict['name'])
print(mydict["age"])

print(type(mydict))

print(type(mydict["name"]))
print(type(mydict["age"]))

# mydict.__setitem__("qualification", 'M.Tech')
mydict["qualification"] = "MTech"

print(mydict)

print(mydict.pop('name'))
print(mydict)

print(mydict.values())

print(type(mydict.values()))

print(list(mydict.values()))

#Pandas

series = pd.Series([2, 345, 465, 457, 56, 75, 67])
print(series)
print(series.dtype)
print(series.loc[1])
print(series.iloc[2])

series = pd.Series([2, 34, 21, 56, 43, 87, 81], index=[1, 2, 3, 4, 5, 6, 7])
print(series)
print(series.loc[1])
print(series.iloc[1])

series = pd.Series([2, 43, 'ab', 7, '78'], index = ['a', 'b', 'c', 'd', 'e'])
print(series)
print(series.dtype)
print(series.loc['a'])
print(series.iloc[0])


#DataFrame

mydict = {"name": ["Alice", "Charlie", "Bob"], "age": [25, 29, 30]}

df = pd.DataFrame(mydict)
print(df)

# mydict = {"name": ["Alice", "Charlie", "Bob"], "age": [25, 29]} #Error - All arrays must be of the same length
# df = pd.DataFrame(mydict)
# print(df)

df = pd.DataFrame(mydict, index = ['emp1', 'emp2', 'emp3'])
print(df)

print(df.dtypes)

print(df.loc['emp1'])
print(df.iloc[1])


print(df["name"])

print(df.loc['emp1']["age"])
print(df.loc[['emp1'], ["name", "age"]])

print(df['name'].loc['emp3'])

#To add new row to existing data frame

new_df = pd.DataFrame({ "name": ["John"], "age": [31] }, index = ['emp4'])

df = pd.concat([df, new_df])
print(df)


data_set = pd.read_csv('D:/Coding/AI-Engineering/data_set/employees_messy.csv')
print(data_set)
print(data_set.to_string())


data_set = pd.read_csv('D:/Coding/AI-Engineering/data_set/employees_messy.csv', index_col='employee_id')
print(data_set)


print(data_set['name'])

filtered_data = data_set[data_set['age'] > 30]
print(len(filtered_data))

filtered_data = data_set[(data_set['age'] > 30) | (data_set['department'] == 'HR')]
print(len(filtered_data))

print(data_set.loc[178:194:2])


#Aggregations
df = pd.read_csv('D:/Coding/AI-Engineering/data_set/employees_messy.csv')
print(df.sum(numeric_only = True))

print(df.mean(numeric_only=True))
print(df.median(numeric_only=True))
print(df.min(numeric_only=True))
print(df.max(numeric_only=True))

print(df["age"].max())


print(df.groupby('department')['experience_years'].mean())

#Cleaning up messy data

print(df.columns.tolist())

cleaned_data = df.drop(columns = ['remote', 'join_date'])
print(cleaned_data.to_string())
print(cleaned_data.columns.tolist())

print(len(cleaned_data))

cleaned_data = cleaned_data.dropna(subset = ['name', 'age'])
print(len(cleaned_data))

cleaned_data = cleaned_data.drop_duplicates(subset=['name'])
print(len(cleaned_data))

print("#######################################")

cleaned_data = cleaned_data.fillna({"age" : "30.0"})
print(cleaned_data.to_string())

cleaned_data = cleaned_data.fillna({'department' : "None"})
print(cleaned_data.to_string())

cleaned_data = cleaned_data.replace({"department" : {"Data" : "DATA", "Engineering" : "ENGINEERING"}})
print(cleaned_data.to_string())