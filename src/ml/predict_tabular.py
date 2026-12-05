
from pathlib import Path
import joblib
import pandas as pd

# Locate saved model
ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT / "models" / "tuned_logistic_regression.joblib"

# Load trained pipeline
model = joblib.load(MODEL_PATH)

# Sample survey input
# Binary values: 1 = No, 2 = Yes
sample = {
    "GENDER": "M",
    "AGE": 65,
    "SMOKING": 2,
    "YELLOW_FINGERS": 2,
    "ANXIETY": 1,
    "PEER_PRESSURE": 1,
    "CHRONIC DISEASE": 2,
    "FATIGUE": 2,
    "ALLERGY": 1,
    "WHEEZING": 2,
    "ALCOHOL CONSUMING": 1,
    "COUGHING": 2,
    "SHORTNESS OF BREATH": 2,
    "SWALLOWING DIFFICULTY": 1,
    "CHEST PAIN": 2
}

# Convert input into a DataFrame
input_data = pd.DataFrame([sample])

# Convert binary values: 1 -> 0, 2 -> 1
binary_columns = [
    col for col in input_data.columns
    if col not in ["GENDER", "AGE"]
]

input_data[binary_columns] = input_data[binary_columns].replace({
    1: 0,
    2: 1
})

# Generate prediction
prediction = model.predict(input_data)[0]

# Convert numeric output into survey label
result = "YES" if prediction == 1 else "NO"

print("\n===== TABULAR MODEL PREDICTION =====")
print("Predicted survey label:", result)
print("Model loaded from:", MODEL_PATH)
print("\nNote: This is an educational model output,")
print("not a medical diagnosis.")
