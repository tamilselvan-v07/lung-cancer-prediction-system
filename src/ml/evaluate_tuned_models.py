
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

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

# 2. Clean dataset
df.columns = df.columns.str.strip()
df = df.drop_duplicates()

# 3. Convert binary features
binary_columns = [
    col for col in df.columns
    if col not in ["GENDER", "AGE", "LUNG_CANCER"]
]

df[binary_columns] = df[binary_columns].replace({
    1: 0,
    2: 1
})

# 4. Convert target
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({
    "NO": 0,
    "YES": 1
})

# 5. Separate features and target
X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]

# 6. Same train/test split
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

# 8. Tuned models
models = {
    "Tuned Logistic Regression": LogisticRegression(
        C=0.01,
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ),

    "Tuned Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_leaf=1,
        class_weight="balanced",
        random_state=42
    )
}

# 9. Train and evaluate
for name, classifier in models.items():

    model = Pipeline([
        ("preprocessing", preprocessor),
        ("classifier", classifier)
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print(f"\n{name}")
    print("=" * 45)

    print(
        "Accuracy:",
        round(accuracy_score(y_test, y_pred) * 100, 2),
        "%"
    )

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

print("\nTuned model evaluation completed!")
