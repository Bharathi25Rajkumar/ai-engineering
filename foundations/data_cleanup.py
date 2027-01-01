import pandas as pd

df = pd.read_csv('D:/Coding/AI-Engineering/data_set/students_messy.csv')
print(df.to_string())
print(df.columns.tolist())

print(len(df))
print(df.isna().sum())

df = df.dropna(subset=['student_id', 'name'])
df = df.drop_duplicates(subset=['student_id'])
print(len(df))

df['name'] = df['name'].str.strip().str.title()
df = df.replace({'tutoring': {'Y': 'Yes', 'N': 'No'}})


for col in ['attendance_pct', 'math', 'english', 'science']:
    df[col] = df[col].where(df[col].between(0, 100))

df = df.fillna({
    'study_hours_per_week': df['study_hours_per_week'].median(),
    'attendance_pct': df['attendance_pct'].median()
})

df = df.sort_values('student_id')
df = df.set_index('student_id')
print(df.isna().sum())
print(df.to_string())

df.to_csv('D:/Coding/AI-Engineering/data_set/students_clean.csv')
