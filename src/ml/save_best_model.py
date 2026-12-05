
from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Project paths
ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = ROOT / "datasets" / "tabular" / "survey_lung_cancer.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "tuned_logistic_regression.joblib"

# Load and clean dataset
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip()
df = df.drop_duplicates()

# Convert binary values: 1 -> 0, 2 -> 1
binary_columns = [
    col for col in df.columns
    if col not in ["GENDER", "AGE", "LUNG_CANCER"]
]
df[binary_columns] = df[binary_columns].replace({1: 0, 2: 1})

# Convert target labels
df["LUNG_CANCER"] = df["LUNG_CANCER"].map({
    "NO": 0,
    "YES": 1
})

X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]

# Keep the same training split used during evaluation
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("gender", OneHotEncoder(handle_unknown="ignore"), ["GENDER"]),
        ("age", StandardScaler(), ["AGE"])
    ],
    remainder="passthrough"
)

# Selected tuned model
model = Pipeline([
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        C=0.01,
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

# Train on training data
model.fit(X_train, y_train)

# Create model directory if needed
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Save complete pipeline
joblib.dump(model, MODEL_PATH)

print("Model saved successfully!")
print("Model:", MODEL_PATH)
print("Training records:", len(X_train))
print("Test records reserved:", len(X_test))
