
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
df = pd.read_csv("datasets/tabular/survey_lung_cancer.csv")

# 2. Clean column names
df.columns = df.columns.str.strip()

# 3. Remove exact duplicate records
df = df.drop_duplicates().copy()

# 4. Convert binary survey features
binary_columns = [
    "SMOKING", "YELLOW_FINGERS", "ANXIETY",
    "PEER_PRESSURE", "CHRONIC DISEASE", "FATIGUE",
    "ALLERGY", "WHEEZING", "ALCOHOL CONSUMING",
    "COUGHING", "SHORTNESS OF BREATH",
    "SWALLOWING DIFFICULTY", "CHEST PAIN"
]

for column in binary_columns:
    df[column] = df[column].map({1: 0, 2: 1})

# 5. Convert target labels
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({
    "NO": 0,
    "YES": 1
})

# 6. Separate features and target
X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]

# 7. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 8. Preprocess categorical and numerical features
preprocessor = ColumnTransformer(
    transformers=[
        ("gender", OneHotEncoder(handle_unknown="ignore"), ["GENDER"]),
        ("age", StandardScaler(), ["AGE"])
    ],
    remainder="passthrough"
)

# 9. Create Logistic Regression pipeline
model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ))
])

# 10. Train model
model.fit(X_train, y_train)

# 11. Predict test records
y_pred = model.predict(X_test)

# 12. Evaluate model
print("\n===== LOGISTIC REGRESSION RESULTS =====")

print("Accuracy:",
      round(accuracy_score(y_test, y_pred) * 100, 2), "%")

print("Balanced Accuracy:",
      round(balanced_accuracy_score(y_test, y_pred) * 100, 2), "%")

print("\n===== CONFUSION MATRIX =====")
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["NO", "YES"],
    zero_division=0
))

print("Model training and evaluation completed!")
