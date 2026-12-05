
from pathlib import Path

import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from cnn_model import LungCancerCNN


# ==========================================
# 1. CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

VAL_DIR = (
    PROJECT_ROOT
    / "datasets"
    / "ct-scans"
    / "processed"
    / "validation"
)

MODEL_DIR = PROJECT_ROOT / "models"

IMAGE_SIZE = 224
BATCH_SIZE = 16

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("===== CNN VERSION COMPARISON =====")
print("Device:", device)

if device.type == "cuda":
    print("GPU:", torch.cuda.get_device_name(0))


# ==========================================
# 2. VALIDATION DATASET
# ==========================================

val_transform = transforms.Compose([

    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

])

val_dataset = datasets.ImageFolder(
    VAL_DIR,
    transform=val_transform
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0
)

class_names = val_dataset.classes
num_classes = len(class_names)

print("Validation images:", len(val_dataset))
print("Classes:", class_names)


# ==========================================
# 3. MODEL CHECKPOINT PATHS
# ==========================================

model_paths = {

    "Version 1": MODEL_DIR / "cnn_best.pth",

    "Version 2": MODEL_DIR / "cnn_v2_best.pth",

    "Version 3": MODEL_DIR / "cnn_v3_best.pth"

}


# ==========================================
# 4. LOAD MODEL CHECKPOINT
# ==========================================

def load_model(model_path):

    if not model_path.exists():

        raise FileNotFoundError(
            f"Checkpoint not found: {model_path}"
        )

    checkpoint = torch.load(
        model_path,
        map_location=device,
        weights_only=True
    )

    model = LungCancerCNN(
        num_classes=num_classes
    )

    # Support both raw state dictionaries
    # and checkpoint dictionaries.

    if isinstance(checkpoint, dict):

        if "model_state_dict" in checkpoint:

            state_dict = checkpoint["model_state_dict"]

        else:

            state_dict = checkpoint

    else:

        state_dict = checkpoint

    model.load_state_dict(state_dict)

    model = model.to(device)

    model.eval()

    return model


# ==========================================
# 5. EVALUATE MODEL
# ==========================================

def evaluate_model(model):

    all_predictions = []
    all_labels = []

    with torch.no_grad():

        for images, labels in val_loader:

            images = images.to(device)

            outputs = model(images)

            predictions = torch.argmax(
                outputs,
                dim=1
            )

            all_predictions.extend(
                predictions.cpu().tolist()
            )

            all_labels.extend(
                labels.tolist()
            )

    # Confusion matrix:
    # Rows = Actual
    # Columns = Predicted

    matrix = torch.zeros(
        num_classes,
        num_classes,
        dtype=torch.int64
    )

    for actual, predicted in zip(
        all_labels,
        all_predictions
    ):

        matrix[actual, predicted] += 1

    # Calculate class metrics

    class_results = []

    for index, class_name in enumerate(class_names):

        tp = matrix[index, index].item()

        fp = (
            matrix[:, index].sum().item() - tp
        )

        fn = (
            matrix[index, :].sum().item() - tp
        )

        precision = (
            tp / (tp + fp)
            if tp + fp > 0 else 0
        )

        recall = (
            tp / (tp + fn)
            if tp + fn > 0 else 0
        )

        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall > 0 else 0
        )

        class_results.append({

            "name": class_name,

            "precision": precision,

            "recall": recall,

            "f1": f1

        })

    correct = sum(
        p == a
        for p, a in zip(
            all_predictions,
            all_labels
        )
    )

    accuracy = correct / len(all_labels)

    macro_f1 = sum(
        item["f1"] for item in class_results
    ) / num_classes

    return accuracy, macro_f1, matrix, class_results


# ==========================================
# 6. EVALUATE ALL THREE MODELS
# ==========================================

results = {}

for version, model_path in model_paths.items():

    print("\n" + "=" * 45)
    print(version.upper())
    print("=" * 45)

    try:

        model = load_model(model_path)

        accuracy, macro_f1, matrix, class_results = (
            evaluate_model(model)
        )

        results[version] = {

            "accuracy": accuracy,

            "macro_f1": macro_f1,

            "matrix": matrix,

            "class_results": class_results

        }

        print("\nConfusion Matrix:")
        print(matrix.numpy())

        print("\nClass-wise Results:")

        for item in class_results:

            print(
                f"{item['name']:<12}"
                f" Precision: {item['precision']:.3f}"
                f" Recall: {item['recall']:.3f}"
                f" F1: {item['f1']:.3f}"
            )

        print(
            f"\nValidation Accuracy: {accuracy * 100:.2f}%"
        )

        print(
            f"Validation Macro F1: {macro_f1:.4f}"
        )

        del model

        if device.type == "cuda":
            torch.cuda.empty_cache()

    except Exception as error:

        print("Could not evaluate this model.")
        print("Error:", error)


# ==========================================
# 7. FINAL COMPARISON
# ==========================================

print("\n")
print("=" * 55)
print("FINAL CNN VERSION COMPARISON")
print("=" * 55)

print(
    f"{'Model':<15}"
    f"{'Accuracy':<15}"
    f"{'Macro F1':<12}"
)

for version, result in results.items():

    print(
        f"{version:<15}"
        f"{result['accuracy'] * 100:<15.2f}"
        f"{result['macro_f1']:<12.4f}"
    )


# ==========================================
# 8. SELECT BEST MODEL
# ==========================================

if results:

    best_version = max(
        results,
        key=lambda name: results[name]["macro_f1"]
    )

    print("\nBest model based on validation Macro F1:")

    print(best_version)

    print(
        "Best Macro F1:",
        round(results[best_version]["macro_f1"], 4)
    )

else:

    print("\nNo models could be evaluated.")

print("\nComparison completed.")
