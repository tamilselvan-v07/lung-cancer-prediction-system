
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC

from sklearn.metrics import make_scorer, recall_score

# 1. Load dataset
ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "datasets" / "tabular" / "survey_lung_cancer.csv"

df = pd.read_csv(DATA_PATH)

# 2. Clean dataset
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

# 6. Keep the same training and testing split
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

# 8. Define all four models
models = {
    "Logistic Regression": LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42
    ),

    "Decision Tree": DecisionTreeClassifier(
        class_weight="balanced",
        random_state=42
    ),

    "SVM": SVC(
        kernel="rbf",
        class_weight="balanced",
        random_state=42
    )
}

# 9. Five-fold stratified cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# 10. Evaluation metrics
scoring = {
    "accuracy": "accuracy",
    "balanced_accuracy": "balanced_accuracy",
    "yes_recall": make_scorer(recall_score, pos_label=1),
    "no_recall": make_scorer(recall_score, pos_label=0),
    "yes_f1": "f1"
}

# 11. Evaluate each model
print("\n5-FOLD CROSS-VALIDATION RESULTS")
print("=" * 60)

for name, classifier in models.items():

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("classifier", classifier)
    ])

    results = cross_validate(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    print(f"\n{name}")
    print("-" * 40)

    for metric in scoring:
        scores = results[f"test_{metric}"]

        print(
            f"{metric}: "
            f"{scores.mean() * 100:.2f}% "
            f"(+/- {scores.std() * 100:.2f}%)"
        )

print("\nCross-validation completed!")
print("The 56-record test set has not been used.")
