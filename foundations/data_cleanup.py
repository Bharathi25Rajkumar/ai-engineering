import pandas as pd

#read csv file
df = pd.read_csv('D:/Coding/AI-Engineering/data_set/students_messy.csv')
print(df.to_string())
print(df.columns.tolist())

print(len(df))

#checking no of null values in each column
print(df.isna().sum())

#removing rows with duplicate student id
df = df.drop_duplicates(subset=['student_id'])
print(len(df))

#removing the leading and trailing spaces and standardizing the case for name column
df['name'] = df['name'].str.strip().str.title()

#replacing 'Y' or 'N' with 'Yes' or 'No' in tutoring column
df = df.replace({'tutoring': {'Y': 'Yes', 'N': 'No'}})

#turning values outside 0 to 100 into blanks
for col in ['attendance_pct', 'math', 'english', 'science']:
    df[col] = df[col].where(df[col].between(0, 100))


#filling the blanks with median
for col in ['math', 'science', 'english']:
    df[col] = df[col].fillna(df[col].median())


#filling the blanks with median for 'study_hours_per_week' and 'attendance_pct' columns 
df = df.fillna({
    'study_hours_per_week': df['study_hours_per_week'].median(),
    'attendance_pct': df['attendance_pct'].median()
})

#sorting the data in asc order based on student_id
df = df.sort_values('student_id')

#setting student id as index
df = df.set_index('student_id')
print(df.isna().sum())
print(df.to_string())

#saving the cleaned data
df.to_csv('D:/Coding/AI-Engineering/data_set/students_clean.csv')


#----------------------------------------------------Order Data Clean up----------------------------------------------------


#orders data clean up
order_data = pd.read_csv('D:/Coding/AI-Engineering/data_set/orders_messy.csv')
print(order_data.to_string())
print(len(order_data))
print(order_data.columns.tolist())

#Finding the unique values
for col in ['category', 'payment_method', 'status']:
    print(f"{col}: {order_data[col].unique().tolist()}")

#removing leading and trailing spaces and standardizing the case
for col in ['product', 'category', 'status']:
    order_data[col] = order_data[col].str.strip().str.title()


for col in ['category', 'payment_method', 'status']:
    print(f"{col}: {order_data[col].unique().tolist()}")

#removing special characters like '$' in total column and converting to numeric
order_data['total'] = order_data['total'].str.replace('$', '', regex = False)
order_data['total'] = pd.to_numeric(order_data['total'])

#removing duplicate orders
order_data = order_data.drop_duplicates(subset=['order_id'])


#Changing the date format and standardizing it
order_data['order_date'] = pd.to_datetime(order_data['order_date'], format='mixed')
print(order_data['order_date'].dtype)

#Filling the blanks with "Unknown" in payment method as we cannot derive this based on other columns
order_data['payment_method'] = order_data['payment_method'].fillna('Unknown')
print(order_data['payment_method'].unique().tolist())


#-----To update invalid quantity with real quantity-----

#price of one item after applying discount
price_of_one_item = order_data['unit_price'] * (1 - (order_data['discount_pct'] / 100))

#real quantity is calculated for every order
real_quantity = (order_data['total'] / price_of_one_item).round()
print(real_quantity)

#finding bad rows
bad = (order_data['quantity'] < 1) | (order_data['quantity'] > 100)
print(bad)

#putting real quantity in the bad rows
order_data.loc[bad, 'quantity'] = real_quantity[bad]


#-----To Fill the blanks in discount-----
#calculating the full price of an order -> no of items * unit price
full_price = order_data['unit_price'] * order_data['quantity']

#calculating the discount based on the full price and actual price paid
discount = ((full_price - order_data['total']) / full_price * 100).round()

#filling the blanks with right discount pct
order_data['discount_pct'] = order_data['discount_pct'].fillna(discount)

print(order_data.isna().sum())

order_data = order_data.sort_values('order_id')
order_data.to_csv('D:/Coding/AI-Engineering/data_set/orders_clean.csv', index=False)


#-----------------------------------------------------Weather Data Clean up-----------------------------------------------------


wd = pd.read_csv('D:/Coding/AI-Engineering/data_set/weather_messy.csv')

print(wd.columns.tolist())
print(len(wd))

#Updating the date format
wd['date'] = pd.to_datetime(wd['date'], format='mixed')
print(wd['date'])


#removing duplicate readings
wd = wd.drop_duplicates(subset=['reading_id'])
print(len(wd))

#removing leading and trailing spaces and standardizing the case
for col in ['city', 'condition']:
    wd[col] = wd[col].str.strip().str.title()


#making the impossible values as blank
wd['max_temp_c'] = wd['max_temp_c'].where(wd['max_temp_c'].between(-50, 60))
wd['humidity_pct'] = wd['humidity_pct'].where(wd['humidity_pct'].between(0, 100))

#filling the blank temp and humidity with the median of same city
for col in ['max_temp_c', 'humidity_pct']:
    city_median = wd.groupby('city')[col].transform('median')
    wd[col] = wd[col].fillna(city_median.round(1))


#filling the blank rainfall with median of the same city and condition
rain_median = wd.groupby(['city', 'condition'])['rainfall_mm'].transform('median')
wd['rainfall_mm'] = wd['rainfall_mm'].fillna(rain_median.round(1))

print(wd.isna().sum())
wd = wd.sort_values('reading_id')
wd.to_csv('D:/Coding/AI-Engineering/data_set/weather_clean.csv', index=False)

#quick checks
print(wd.isna().sum())                               # all 0
print(wd['reading_id'].duplicated().sum())           # 0
print(wd['city'].unique().tolist())                  # 3 cities
print(wd['condition'].unique().tolist())             # 3 conditions
print(wd['max_temp_c'].min(), wd['max_temp_c'].max())
print(wd['humidity_pct'].max())                      # 100 or less
print((wd['max_temp_c'] < wd['min_temp_c']).sum())   # 0