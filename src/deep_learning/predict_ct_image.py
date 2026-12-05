
from pathlib import Path
import sys

import torch
from torchvision import transforms
from PIL import Image

from cnn_model import LungCancerCNN


# ==========================================
# 1. CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "cnn_best.pth"

IMAGE_SIZE = 224

CLASS_NAMES = ["Benign", "Malignant", "Normal"]

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


# ==========================================
# 2. IMAGE TRANSFORMATION
# ==========================================

transform = transforms.Compose([

    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

])


# ==========================================
# 3. LOAD TRAINED MODEL
# ==========================================

def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}"
        )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=device,
        weights_only=True
    )

    model = LungCancerCNN(num_classes=3)

    if "model_state_dict" in checkpoint:
        state_dict = checkpoint["model_state_dict"]
    else:
        state_dict = checkpoint

    model.load_state_dict(state_dict)

    model.to(device)
    model.eval()

    return model


# ==========================================
# 4. PREDICT CT IMAGE
# ==========================================

def predict_image(image_path):

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = Image.open(image_path).convert("RGB")

    image_tensor = transform(image).unsqueeze(0)

    image_tensor = image_tensor.to(device)

    model = load_model()

    with torch.no_grad():

        outputs = model(image_tensor)

        scores = torch.softmax(outputs, dim=1)

        predicted_index = torch.argmax(
            scores,
            dim=1
        ).item()

    predicted_class = CLASS_NAMES[predicted_index]

    print("\n===== CT IMAGE PREDICTION =====")

    print("Image:", image_path.name)

    print("Predicted class:", predicted_class)

    print("\nModel softmax scores:")

    for index, class_name in enumerate(CLASS_NAMES):

        score = scores[0][index].item() * 100

        print(f"{class_name}: {score:.2f}%")

    print("\nEducational research output only.")
    print("This model is not validated for medical diagnosis.")


# ==========================================
# 5. MAIN
# ==========================================

if __name__ == "__main__":

    if len(sys.argv) < 2:

        print("Usage:")
        print(
            'python predict_ct_image.py "path_to_ct_image.jpg"'
        )

        sys.exit(1)

    predict_image(sys.argv[1])
