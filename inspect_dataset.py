
import pandas as pd

# Load dataset
df = pd.read_csv("datasets/tabular/survey_lung_cancer.csv")

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DATASET INFORMATION =====")
df.info()

print("\n===== TARGET DISTRIBUTION =====")
print(df["LUNG_CANCER"].value_counts())
