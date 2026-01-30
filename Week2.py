#Task: Load a CSV dataset, perform basic filtering, and generate summary statistics using Pandas.
import pandas as pd

def load_dataset():
    #Load CSV dataset into a Pandas DataFrame
    return pd.read_csv("titanic.csv")

def basic_overview(df):
    #Display basic dataset information
    print("===== DATASET INFO =====")
    df.info()
    print("\n===== FIRST 5 ROWS =====")
    print(df.head())

def summary_statistics(df):
    #Generate summary statistics for numerical columns
    print("\n===== SUMMARY STATISTICS =====")
    print(df.describe())

def perform_filtering(df):
    #Perform multiple filtering operations
    
    # 1. Passengers who survived
    survived = df[df["Survived"] == 1]
    print("\nSurvived passengers:", len(survived))

    # 2. Female passengers who survived
    female_survivors = df[(df["Survived"] == 1) & (df["Gender"] == "female")]
    print("Female survivors:", len(female_survivors))

    # 3. Passengers aged between 20 and 40
    age_20_40 = df[(df["Age"] >= 20) & (df["Age"] <= 40)]
    print("Passengers aged 20–40:", len(age_20_40))

    # 4. First-class passengers with fare > 100
    rich_first_class = df[(df["Pclass"] == 1) & (df["Fare"] > 100)]
    print("First-class passengers with fare > 100:", len(rich_first_class))

    # 5. Passengers traveling alone
    alone_passengers = df[(df["SibSp"] == 0) & (df["Parch"] == 0)]
    print("Passengers traveling alone:", len(alone_passengers))

    # 6. Passengers with missing age
    missing_age = df[df["Age"].isnull()]
    print("Passengers with missing age:", len(missing_age))

    # 7. Passengers embarked from ports C or S
    embarked_cs = df[df["Embarked"].isin(["C", "S"])]
    print("Passengers embarked from C or S:", len(embarked_cs))

    # 8. Children who survived (age < 12)
    child_survivors = df[(df["Age"] < 12) & (df["Survived"] == 1)]
    print("Children who survived:", len(child_survivors))

    # 9. High-fare passengers (top 5%)
    fare_threshold = df["Fare"].quantile(0.95)
    high_fare = df[df["Fare"] > fare_threshold]
    print("High fare passengers (top 5%):", len(high_fare))

    # 10. Survivors from first class (selected columns)
    survivors_first_class = df.loc[
        (df["Survived"] == 1) & (df["Pclass"] == 1),
        ["Name", "Age", "Gender", "Fare"]
    ]

    print("\n===== SAMPLE: SURVIVED FIRST-CLASS PASSENGERS =====")
    print(survivors_first_class.head())

df = load_dataset()
basic_overview(df)
summary_statistics(df)
perform_filtering(df)