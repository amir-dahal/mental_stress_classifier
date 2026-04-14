import pandas as pd
import os


# 1. File paths

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

RAW_DATA_PATH = os.path.join(DATA_DIR, "stress_preprocessed.csv")
CLEAN_DATA_PATH = os.path.join(DATA_DIR, "stress_cleaned.csv")


# 2. Load dataset

df = pd.read_csv(RAW_DATA_PATH)

print("Original columns:")
print(df.columns)
print("\nFirst 5 rows:")
print(df.head())



# 3. Separate features and target


target_column = 'stress_type'

# Drop non-questionnaire columns if needed

drop_columns = ["gender","age"] 

df = df.drop(columns=drop_columns)

# 4. Handle missing values

df.fillna(df.median(numeric_only=True), inplace=True)


# 5. Rename target for clarity

df.rename(columns={'stress_type': 'StressLevel'}, inplace=True)

# 6. Save cleaned dataset

df.to_csv(CLEAN_DATA_PATH, index=False)

print("\n Dataset cleaned successfully!")
print("Saved as:", CLEAN_DATA_PATH)
print("\nFinal columns:")
print(df.columns)

