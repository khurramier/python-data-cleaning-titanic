import pandas as pd

# Import data file
df = pd.read_csv('data/raw/titanic.csv')

# Find  and drop dupliates (if any)
dups = df.duplicated().sum()
print(f'Duplicates = {dups}')
df = df.drop_duplicates()
# Manage datatype mismatch 
df['PassengerId'] = df['PassengerId'].astype(int)
df['Survived'] = df['Survived'].astype(int)
df['Pclass'] = df ['Pclass'].astype('category')
df['Name'] = df['Name'].astype(str)
df['Sex'] = df['Sex'].astype('category')

# Fill missing cells of Age with mean of passengars' age
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Continue managing datatype mismatch
df['SibSp'] = df['SibSp'].astype(int)
df['Parch'] = df['Parch'].astype(int)
df['Ticket'] = df['Ticket'].astype(str)

# Drop Cabin column as it not important and 
# contains too many (687) missing values
df= df.drop(columns=['Cabin'])

# Drop missing values in Embarked colum as
# number is too small (2)
df = df.dropna(subset=['Embarked'])
df['Embarked'] = df['Embarked'].astype('category')
df.to_csv ('data/clean/titanic_cleaned.csv')
print("✔ Cleaning complete. File saved to data/clean/titanic_cleaned.csv")