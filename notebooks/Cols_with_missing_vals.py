import pandas as pd

df = pd.read_csv('data/raw/titanic.csv')

print("\n📌 Age column (with missing values):")
print(df['Age'].value_counts(dropna=False))

print("\n📌 Cabin column (with missing values):")
print(df['Cabin'].value_counts(dropna=False))

print("\n📌 Embarked column (with missing values):")
print(df['Embarked'].value_counts(dropna=False))
