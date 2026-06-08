import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("Penguins Data.csv")

print(df.isnull().any())
print(df.isnull().sum())

sns.heatmap(df.isnull(), cbar=False)
plt.show()

df['Island'].fillna(df['Island'].mode()[0], inplace=True)
df['Gender'].fillna(df['Gender'].mode()[0], inplace=True)

df['Culmen Length (mm)'].fillna(df['Culmen Length (mm)'].mean(), inplace=True)
df['Culmen Depth (mm)'].fillna(df['Culmen Depth (mm)'].mean(), inplace=True)
df['Flipper Length (mm)'].fillna(df['Flipper Length (mm)'].mean(), inplace=True)
df['Body Mass (g)'].fillna(df['Body Mass (g)'].mean(), inplace=True)

print(df.isnull().sum())