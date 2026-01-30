# Task: Create visual summaries (histograms, box plots, scatter plots) for a dataset and explain insights.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the Dataset
df = pd.read_csv("titanic.csv")
print(df.head())

# Select Numeric Columns
numeric_cols = ['Age', 'Fare', 'SibSp', 'Parch']
df_num = df[numeric_cols]

# Descriptive Statistics
for col in numeric_cols:
    data = df_num[col].dropna()

    mean_val = data.mean()
    median_val = data.median()
    mode_val = data.mode().iloc[0]
    std_val = data.std()
    percentiles_val = np.percentile(data, [25, 50, 75])

    print(f"\nColumn: {col}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Median: {median_val:.2f}")
    print(f"Mode: {mode_val}")
    print(f"Standard Deviation: {std_val:.2f}")
    print(f"25th, 50th, 75th Percentiles: {percentiles_val}")

# Histograms
for col in numeric_cols:
    plt.figure(figsize=(8, 5))
    plt.hist(df_num[col].dropna(), bins=20)
    plt.title(f"{col} Distribution")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.show()

# Box Plots
for col in numeric_cols:
    plt.figure(figsize=(6, 4))
    plt.boxplot(df_num[col].dropna(), vert=True)
    plt.title(f"{col} Box Plot")
    plt.ylabel(col)
    plt.grid(True)
    plt.show()

# Scatter Plot: Age vs Fare
plt.figure(figsize=(8, 5))
plt.scatter(df['Age'], df['Fare'])
plt.title("Scatter Plot: Age vs Fare")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.grid(True)
plt.show()

# Correlation Heatmap 
corr_matrix = df_num.corr()

plt.figure(figsize=(6, 5))
plt.imshow(corr_matrix)
plt.colorbar()

plt.xticks(range(len(numeric_cols)), numeric_cols, rotation=45)
plt.yticks(range(len(numeric_cols)), numeric_cols)

# Add correlation values on cells
for i in range(len(numeric_cols)):
    for j in range(len(numeric_cols)):
        plt.text(j, i, f"{corr_matrix.iloc[i, j]:.2f}",
                 ha="center", va="center")

plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()