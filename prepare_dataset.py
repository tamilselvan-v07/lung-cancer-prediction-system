
import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Load dataset
df = pd.read_csv("datasets/tabular/survey_lung_cancer.csv")

# 2. Clean column names
df.columns = df.columns.str.strip()

# 3. Remove exact duplicate rows
df = df.drop_duplicates().copy()

print("Records after duplicate removal:", len(df))

# 4. Convert binary survey features: 1 = No, 2 = Yes
binary_columns = [
    "SMOKING",
    "YELLOW_FINGERS",
    "ANXIETY",
    "PEER_PRESSURE",
    "CHRONIC DISEASE",
    "FATIGUE",
    "ALLERGY",
    "WHEEZING",
    "ALCOHOL CONSUMING",
    "COUGHING",
    "SHORTNESS OF BREATH",
    "SWALLOWING DIFFICULTY",
    "CHEST PAIN"
]

for column in binary_columns:
    df[column] = df[column].map({1: 0, 2: 1})

# 5. Convert target: NO = 0, YES = 1
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({
    "NO": 0,
    "YES": 1
})

# 6. Separate input features and target
X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]

# 7. Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 8. Display results
print("\n===== INPUT AND TARGET =====")
print("X shape:", X.shape)
print("y shape:", y.shape)

print("\n===== DATA SPLIT =====")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\n===== TRAINING CLASS DISTRIBUTION =====")
print(y_train.value_counts())

print("\n===== TESTING CLASS DISTRIBUTION =====")
print(y_test.value_counts())

print("\n===== SAMPLE INPUT DATA =====")
print(X_train.head())

print("\nDataset preparation completed!")
