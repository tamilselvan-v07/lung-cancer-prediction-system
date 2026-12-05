
import pandas as pd

# Load dataset
df = pd.read_csv("datasets/tabular/survey_lung_cancer.csv")

# Clean column names
df.columns = df.columns.str.strip()

print("===== CLEAN COLUMN NAMES =====")
print(df.columns.tolist())

# Check duplicate records
print("\n===== DUPLICATE RECORDS =====")
print("Duplicates:", df.duplicated().sum())

# Check unique values in every column
print("\n===== UNIQUE VALUES =====")
for column in df.columns:
    print(f"{column}: {df[column].unique()}")

# Check age statistics
print("\n===== AGE STATISTICS =====")
print(df["AGE"].describe())

# Check target percentages
print("\n===== TARGET PERCENTAGES =====")
print(df["LUNG_CANCER"].value_counts(normalize=True) * 100)

# Check target labels
print("\n===== TARGET LABELS =====")
print(df["LUNG_CANCER"].unique())
