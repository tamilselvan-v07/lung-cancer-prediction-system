
from pathlib import Path
from io import BytesIO
import sys
import os
import joblib
import pandas as pd

from flask import Flask, request, jsonify
from PIL import Image

try:
    import torch
    from torchvision import transforms
    TORCH_AVAILABLE = True
except ImportError:
    torch = None
    transforms = None
    TORCH_AVAILABLE = False

# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

app = Flask(__name__)

ROOT = Path(__file__).resolve().parents[2]

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

# Survey model
SURVEY_MODEL_PATH = ROOT / "models" / "tuned_logistic_regression.joblib"

model = joblib.load(SURVEY_MODEL_PATH)

# CT model
DEEP_LEARNING_PATH = ROOT / "src" / "deep_learning"

sys.path.insert(0, str(DEEP_LEARNING_PATH))

if TORCH_AVAILABLE:
    from cnn_model import LungCancerCNN
    DEVICE = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )
else:
    LungCancerCNN = None
    DEVICE = "unavailable (torch not installed)"

CT_MODEL_PATH = ROOT / "models" / "cnn_best.pth"

IMAGE_SIZE = 224

CLASS_NAMES = [
    "Benign",
    "Malignant",
    "Normal"
]

ct_model = None


# ==========================================
# 2. CT IMAGE TRANSFORMATION
# ==========================================

ct_transform = transforms.Compose([

    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

]) if TORCH_AVAILABLE else None


# ==========================================
# 3. LOAD CT MODEL
# ==========================================

def load_ct_model():

    global ct_model

    if not TORCH_AVAILABLE:
        raise RuntimeError(
            "PyTorch (torch/torchvision) is not installed in this Python environment. "
            "Survey predictions work, while CT image inference requires PyTorch."
        )

    if ct_model is not None:
        return ct_model

    if not CT_MODEL_PATH.exists():
        raise FileNotFoundError(
            f"CT model not found: {CT_MODEL_PATH}"
        )

    checkpoint = torch.load(
        CT_MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    new_model = LungCancerCNN(num_classes=3)

    if "model_state_dict" in checkpoint:
        state_dict = checkpoint["model_state_dict"]
    else:
        state_dict = checkpoint

    new_model.load_state_dict(state_dict)

    new_model.to(DEVICE)
    new_model.eval()

    ct_model = new_model

    print("CT model loaded successfully!")
    print("Device:", DEVICE)

    return ct_model


# ==========================================
# 4. SURVEY MODEL FEATURES
# ==========================================

FEATURES = [
    "GENDER",
    "AGE",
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

BINARY_FEATURES = [
    feature for feature in FEATURES
    if feature not in ["GENDER", "AGE"]
]


# ==========================================
# 5. HEALTH CHECK API
# ==========================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "success",
        "message": "Lung Cancer Prediction API is running",
        "device": str(DEVICE)
    })


# ==========================================
# 6. SURVEY PREDICTION API
# ==========================================

@app.route("/api/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "A valid JSON object is required"
            }), 400

        missing = [
            feature for feature in FEATURES
            if feature not in data
        ]

        if missing:
            return jsonify({
                "status": "error",
                "message": "Missing required fields",
                "missing_fields": missing
            }), 400

        gender = str(data["GENDER"]).upper()

        if gender not in ["M", "F"]:
            return jsonify({
                "status": "error",
                "message": "Gender must be M or F"
            }), 400

        try:
            age = int(data["AGE"])
        except (ValueError, TypeError):
            return jsonify({
                "status": "error",
                "message": "Age must be an integer"
            }), 400

        if age < 1 or age > 120:
            return jsonify({
                "status": "error",
                "message": "Age must be between 1 and 120"
            }), 400

        sample = {
            "GENDER": gender,
            "AGE": age
        }

        for feature in BINARY_FEATURES:

            value = data[feature]

            if value not in [1, 2]:
                return jsonify({
                    "status": "error",
                    "message": f"{feature} must be 1 (No) or 2 (Yes)"
                }), 400

            sample[feature] = value

        input_data = pd.DataFrame(
            [sample],
            columns=FEATURES
        )

        input_data[BINARY_FEATURES] = (
            input_data[BINARY_FEATURES].replace({
                1: 0,
                2: 1
            })
        )

        prediction = int(model.predict(input_data)[0])

        result = "YES" if prediction == 1 else "NO"

        response = {
            "status": "success",
            "predicted_survey_label": result,
            "message": "Educational research output only. Not a medical diagnosis."
        }

        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(input_data)[0]

            classes = model.classes_

            scores = {
                str(label): round(float(score) * 100, 2)
                for label, score in zip(classes, probabilities)
            }

            response["model_scores"] = scores

        return jsonify(response)

    except Exception:

        app.logger.exception("Survey prediction failed")

        return jsonify({
            "status": "error",
            "message": "Prediction could not be completed"
        }), 500


# ==========================================
# 7. CT IMAGE PREDICTION API
# ==========================================

@app.route("/api/ct/predict", methods=["POST"])
def predict_ct():

    if not TORCH_AVAILABLE:
        return jsonify({
            "status": "error",
            "message": "CT image prediction is unavailable locally because PyTorch (torch/torchvision) is not installed in .venv. Survey predictions are available."
        }), 503

    try:

        # Check uploaded image

        if "image" not in request.files:

            return jsonify({
                "status": "error",
                "message": "Please upload a CT image using the image field"
            }), 400

        uploaded_file = request.files["image"]

        if uploaded_file.filename == "":

            return jsonify({
                "status": "error",
                "message": "No image selected"
            }), 400

        # Read and validate image

        image_bytes = uploaded_file.read()

        if not image_bytes:

            return jsonify({
                "status": "error",
                "message": "Uploaded image is empty"
            }), 400

        try:

            image = Image.open(
                BytesIO(image_bytes)
            ).convert("RGB")

        except Exception:

            return jsonify({
                "status": "error",
                "message": "Invalid image file. Upload a valid image."
            }), 400

        # Apply transformations

        image_tensor = ct_transform(image).unsqueeze(0)

        image_tensor = image_tensor.to(DEVICE)

        # Load trained CNN

        current_model = load_ct_model()

        # Generate prediction

        with torch.inference_mode():

            outputs = current_model(image_tensor)

            probabilities = torch.softmax(
                outputs,
                dim=1
            )[0]

            predicted_index = int(
                torch.argmax(probabilities).item()
            )

        predicted_class = CLASS_NAMES[predicted_index]

        # Prepare model scores

        scores = {
            class_name: round(
                float(probabilities[index].item()) * 100,
                2
            )
            for index, class_name in enumerate(CLASS_NAMES)
        }

        return jsonify({

            "status": "success",

            "predicted_class": predicted_class,

            "model_scores": scores,

            "device": str(DEVICE),

            "message": (
                "Educational research output only. "
                "This model is not validated for medical diagnosis."
            )

        })

    except Exception:

        app.logger.exception("CT prediction failed")

        return jsonify({
            "status": "error",
            "message": "CT image prediction could not be completed"
        }), 500



# ==========================================
# 8. START FLASK SERVER
# ==========================================

if __name__ == "__main__":

    print("===================================")
    print(" LUNG CANCER PREDICTION API")
    print("===================================")

    print("Survey model:", SURVEY_MODEL_PATH)
    print("CT model:", CT_MODEL_PATH)
    print("Device:", DEVICE)

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
