
from pathlib import Path

import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    GridSearchCV
)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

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

# 6. Train/test split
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

# 8. Pipeline
pipeline = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

# 9. Parameter grid
parameter_grid = {
    "classifier__C": [0.01, 0.1, 1, 10, 100]
}

# 10. Cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# 11. Grid Search
grid_search = GridSearchCV(
    estimator=pipeline,
    param_grid=parameter_grid,
    scoring="balanced_accuracy",
    cv=cv,
    n_jobs=-1,
    verbose=1
)

print("\nLOGISTIC REGRESSION HYPERPARAMETER TUNING")
print("=" * 50)

grid_search.fit(X_train, y_train)

# 12. Best results
print("\nBEST PARAMETERS")
print(grid_search.best_params_)

print("\nBEST CROSS-VALIDATION BALANCED ACCURACY")
print(round(grid_search.best_score_ * 100, 2), "%")

# 13. Show all combinations
results = pd.DataFrame(grid_search.cv_results_)

print("\nALL PARAMETER RESULTS")

print(
    results[
        [
            "param_classifier__C",
            "mean_test_score",
            "std_test_score",
            "rank_test_score"
        ]
    ].to_string(index=False)
)

print("\nLogistic Regression tuning completed!")
