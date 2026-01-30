# Task: Preprocess a dataset: scale numerical columns, encode categoricals,and split into train/test sets 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# Load Dataset
df = pd.read_csv("titanic.csv")
print("Initial Dataset Shape:", df.shape)
print(df.head())

# Handle Missing Values
# Fill missing Age with median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill missing Embarked with mode
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Drop unnecessary columns
df.drop(columns=['Name', 'Ticket', 'Cabin'], inplace=True, errors='ignore')

# Encode Categorical Variables
categorical_cols = ['Gender', 'Embarked', 'Pclass']

# One-Hot Encoding
df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

# Scale Numerical Columns
numeric_cols = ['Age', 'Fare', 'SibSp', 'Parch']

scaler = StandardScaler()
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

# Visualize Scaled Distributions 
for col in numeric_cols:
    plt.figure(figsize=(6, 4))
    plt.hist(df[col], bins=20)
    plt.title(f"Scaled Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.show()

# Define Features and Target
X = df.drop('Survived', axis=1)
y = df['Survived']

# Train/Test Split (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Data Shape:", X_train.shape)
print("Test Data Shape:", X_test.shape)

# Save Processed Datasets
X_train.to_csv("X_train_processed.csv", index=False)
X_test.to_csv("X_test_processed.csv", index=False)
y_train.to_csv("y_train.csv", index=False)
y_test.to_csv("y_test.csv", index=False)
