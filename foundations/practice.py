import pandas as pd

#Series

prices = pd.Series(['$180', '$57'])
print(prices.tolist())

step1 = prices.str.replace('$', '', regex = False)
print(step1.tolist())

step2 = pd.to_numeric(step1)
print(step2.tolist())

answer = step2.sum()
print(answer)


prices = pd.Series(['$5,004', '$198', None])

step1 = prices.str.replace('$', '', regex = False).str.replace(',', '', regex = False)
print(step1.tolist())

step2 = pd.to_numeric(step1)
print(step2.tolist())

answer = step2.sum()
print(answer)


df = pd.read_csv('D:/Coding/AI-Engineering/data_set/orders_messy.csv')
print(df.columns.tolist())

df['total'] = df['total'].str.replace('$', '', regex = False)
# print(df.to_string())

print(df.dtypes)

print(pd.to_numeric(df['total']).sum())


print(df['category'].value_counts())
print(df['category'].value_counts().index.tolist())
print(df['category'].unique().tolist())

df['category'] = df['category'].str.strip().str.title()
print(df['category'].value_counts().index.tolist())