import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("country_vaccinations.csv")

df.head(5)

df.isnull().any()

subset = df.iloc[:5000, :]
sns.heatmap(subset.isnull(), cbar=False, cmap="viridis")
plt.show()

df.head(15)

df.dropna(how="all")

df.fillna(0)

df_dropped = df.dropna()
df_dropped