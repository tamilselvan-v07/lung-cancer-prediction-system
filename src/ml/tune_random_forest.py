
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
from sklearn.ensemble import RandomForestClassifier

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

# 6. Split dataset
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

# 8. Create pipeline
pipeline = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", RandomForestClassifier(
        class_weight="balanced",
        random_state=42
    ))
])

# 9. Define hyperparameter combinations
parameter_grid = {
    "classifier__n_estimators": [100, 200, 300],
    "classifier__max_depth": [3, 5, 10, None],
    "classifier__min_samples_leaf": [1, 2, 4]
}

# 10. Five-fold cross-validation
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

print("\nRANDOM FOREST HYPERPARAMETER TUNING")
print("=" * 50)

grid_search.fit(X_train, y_train)

# 12. Display best results
print("\nBEST PARAMETERS")
print(grid_search.best_params_)

print("\nBEST CROSS-VALIDATION BALANCED ACCURACY")
print(round(grid_search.best_score_ * 100, 2), "%")

# 13. Show top 5 combinations
results = pd.DataFrame(grid_search.cv_results_)

top_results = results.sort_values(
    by="rank_test_score"
).head(5)

print("\nTOP 5 PARAMETER COMBINATIONS")

print(
    top_results[
        [
            "param_classifier__n_estimators",
            "param_classifier__max_depth",
            "param_classifier__min_samples_leaf",
            "mean_test_score",
            "std_test_score",
            "rank_test_score"
        ]
    ].to_string(index=False)
)

print("\nRandom Forest tuning completed!")
print("Best estimator is available as grid_search.best_estimator_")
