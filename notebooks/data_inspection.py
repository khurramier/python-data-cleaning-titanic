import pandas as pd
df = pd.read_csv('data/raw/titanic.csv')
print(df.shape)    #row and columns
df.info()   # data types, non null values
print(df.head().T)  # data sample
print(df.describe(include='all').T)

# Calculate amount of missingness
missing = df.isnull().mean().sort_values(ascending=False)
print(missing)

# Plot missingness 
import missingno as msno
import matplotlib.pyplot as plt
msno.matrix(df)
msno.heatmap(df)
plt.show()

