
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    classification_report
)

# 1. Load dataset
ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "datasets" / "tabular" / "survey_lung_cancer.csv"

df = pd.read_csv(DATA_PATH)

# 2. Clean column names and remove exact duplicates
df.columns = df.columns.str.strip()
df = df.drop_duplicates()

# 3. Convert binary features: 1 -> 0, 2 -> 1
binary_columns = [
    col for col in df.columns
    if col not in ["GENDER", "AGE", "LUNG_CANCER"]
]

df[binary_columns] = df[binary_columns].replace({
    1: 0,
    2: 1
})

# 4. Convert target labels
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({
    "NO": 0,
    "YES": 1
})

# 5. Separate features and target
X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]

# 6. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 7. Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("gender", OneHotEncoder(handle_unknown="ignore"), ["GENDER"]),
        ("age", StandardScaler(), ["AGE"])
    ],
    remainder="passthrough"
)

# 8. Create Decision Tree model
model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", DecisionTreeClassifier(
        class_weight="balanced",
        random_state=42
    ))
])

# 9. Train model
model.fit(X_train, y_train)

# 10. Predict
y_pred = model.predict(X_test)

# 11. Evaluate
print("\nDECISION TREE RESULTS")
print("---------------------")

print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")

print(
    "Balanced Accuracy:",
    round(balanced_accuracy_score(y_test, y_pred) * 100, 2),
    "%"
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["NO", "YES"],
    zero_division=0
))

print("\nDecision Tree training and evaluation completed!")
