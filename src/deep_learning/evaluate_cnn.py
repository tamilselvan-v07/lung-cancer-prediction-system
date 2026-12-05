
from pathlib import Path

import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from cnn_model import LungCancerCNN


# 1. Configuration
DATA_DIR = Path("datasets/ct-scans/processed")
MODEL_PATH = Path("models/cnn_best.pth")

BATCH_SIZE = 16

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

# 2. Image transformation
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# 3. Load test dataset
test_dataset = datasets.ImageFolder(
    DATA_DIR / "test",
    transform=transform
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0
)

class_names = test_dataset.classes
num_classes = len(class_names)

# 4. Load trained model
checkpoint = torch.load(
    MODEL_PATH,
    map_location=device,
    weights_only=True
)

model = LungCancerCNN(
    num_classes=num_classes
).to(device)

model.load_state_dict(checkpoint["model_state_dict"])
model.eval()

print("===== CNN TEST EVALUATION =====")
print("Device:", device)
print("Test images:", len(test_dataset))
print("Classes:", class_names)

# 5. Evaluate predictions
confusion = torch.zeros(
    num_classes,
    num_classes,
    dtype=torch.int64
)

with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(device)
        labels = labels.to(device)

        outputs = model(images)
        predictions = outputs.argmax(dim=1)

        for actual, predicted in zip(labels, predictions):

            confusion[actual.item(), predicted.item()] += 1

# 6. Calculate metrics
total = confusion.sum().item()
correct = confusion.diag().sum().item()

accuracy = correct / total

print("\n===== CONFUSION MATRIX =====")
print("Rows = Actual | Columns = Predicted")
print(confusion.numpy())

print("\n===== CLASSIFICATION REPORT =====")
print(
    f"{'Class':<12}"
    f"{'Precision':>12}"
    f"{'Recall':>12}"
    f"{'F1-score':>12}"
    f"{'Support':>10}"
)

f1_scores = []

for i, name in enumerate(class_names):

    tp = confusion[i, i].item()
    fp = confusion[:, i].sum().item() - tp
    fn = confusion[i, :].sum().item() - tp
    support = confusion[i, :].sum().item()

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    f1_scores.append(f1)

    print(
        f"{name:<12}"
        f"{precision:>12.3f}"
        f"{recall:>12.3f}"
        f"{f1:>12.3f}"
        f"{support:>10}"
    )

macro_f1 = sum(f1_scores) / num_classes

print("\n===== FINAL TEST RESULTS =====")
print(f"Test Accuracy: {accuracy * 100:.2f}%")
print(f"Macro F1-score: {macro_f1:.4f}")

print("\nEvaluation completed!")
