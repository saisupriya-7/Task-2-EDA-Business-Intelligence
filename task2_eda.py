import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# First 5 rows
print("FIRST 5 ROWS")
print(df.head())

# Dataset information
print("\nDATASET INFO")
print(df.info())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Summary statistics
print("\nSUMMARY STATISTICS")
print(df.describe())

# Histograms
df.hist(figsize=(10, 8))
plt.tight_layout()
plt.show()

# Correlation Matrix
numeric_df = df.select_dtypes(include=['number'])

if len(numeric_df.columns) > 1:
    print("\nCORRELATION MATRIX")
    print(numeric_df.corr())

print("\nEDA COMPLETED SUCCESSFULLY")