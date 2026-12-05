
from pathlib import Path

import torch
import torch.nn as nn

from torch.optim import AdamW
from torch.optim.lr_scheduler import ReduceLROnPlateau
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from cnn_model import LungCancerCNN


# =====================================
# 1. CONFIGURATION
# =====================================

DATA_DIR = Path("datasets/ct-scans/processed")
MODEL_DIR = Path("models")

MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "cnn_v2_best.pth"

BATCH_SIZE = 16
EPOCHS = 25
LEARNING_RATE = 0.0003
PATIENCE = 5

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("===== CNN VERSION 2 TRAINING =====")
print("Device:", device)


# =====================================
# 2. IMAGE TRANSFORMATIONS
# =====================================

# Training images: augmentation
train_transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.RandomAffine(
        degrees=10,
        translate=(0.05, 0.05),
        scale=(0.95, 1.05)
    ),

    transforms.ColorJitter(
        brightness=0.10,
        contrast=0.10
    ),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# Validation images: no augmentation
val_transform = transforms.Compose([

    transforms.Resize((224, 224)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# =====================================
# 3. LOAD DATASETS
# =====================================

train_dataset = datasets.ImageFolder(
    DATA_DIR / "train",
    transform=train_transform
)

val_dataset = datasets.ImageFolder(
    DATA_DIR / "validation",
    transform=val_transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=0,
    pin_memory=torch.cuda.is_available()
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0,
    pin_memory=torch.cuda.is_available()
)

class_names = train_dataset.classes
num_classes = len(class_names)

print("\nClasses:", class_names)
print("Training images:", len(train_dataset))
print("Validation images:", len(val_dataset))


# =====================================
# 4. CLASS WEIGHTS
# =====================================

class_counts = torch.bincount(
    torch.tensor(train_dataset.targets),
    minlength=num_classes
).float()

class_weights = (
    len(train_dataset) / (num_classes * class_counts)
).to(device)

print("\nClass counts:", class_counts.tolist())
print("Class weights:", class_weights.cpu().tolist())


# =====================================
# 5. INITIALIZE MODEL
# =====================================

model = LungCancerCNN(
    num_classes=num_classes
).to(device)

criterion = nn.CrossEntropyLoss(
    weight=class_weights
)

optimizer = AdamW(
    model.parameters(),
    lr=LEARNING_RATE,
    weight_decay=0.0001
)

scheduler = ReduceLROnPlateau(
    optimizer,
    mode="max",
    factor=0.5,
    patience=2
)


# =====================================
# 6. VALIDATION FUNCTION
# =====================================

def validate_model():

    model.eval()

    confusion = torch.zeros(
        num_classes,
        num_classes,
        dtype=torch.int64
    )

    with torch.no_grad():

        for images, labels in val_loader:

            images = images.to(device)
            labels = labels.to(device)

            outputs = model(images)
            predictions = outputs.argmax(dim=1)

            for actual, predicted in zip(labels, predictions):

                confusion[
                    actual.item(),
                    predicted.item()
                ] += 1

    recalls = []

    for i in range(num_classes):

        actual_count = confusion[i, :].sum().item()

        recall = (
            confusion[i, i].item() / actual_count
            if actual_count else 0
        )

        recalls.append(recall)

    macro_f1_scores = []

    for i in range(num_classes):

        tp = confusion[i, i].item()
        fp = confusion[:, i].sum().item() - tp
        fn = confusion[i, :].sum().item() - tp

        precision = tp / (tp + fp) if tp + fp else 0
        recall = recalls[i]

        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall else 0
        )

        macro_f1_scores.append(f1)

    macro_f1 = sum(macro_f1_scores) / num_classes

    accuracy = (
        confusion.diag().sum().item()
        / confusion.sum().item()
    )

    return accuracy, macro_f1, confusion


# =====================================
# 7. TRAINING LOOP
# =====================================

best_val_f1 = -1.0
epochs_without_improvement = 0

for epoch in range(EPOCHS):

    model.train()

    train_loss = 0.0
    train_correct = 0
    train_total = 0

    for images, labels in train_loader:

        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs, labels)

        loss.backward()

        optimizer.step()

        train_loss += loss.item() * labels.size(0)

        predictions = outputs.argmax(dim=1)

        train_correct += (
            predictions == labels
        ).sum().item()

        train_total += labels.size(0)

    train_loss /= train_total

    train_accuracy = (
        100 * train_correct / train_total
    )

    # Validation
    val_accuracy, val_macro_f1, confusion = validate_model()

    # Learning rate adjustment
    scheduler.step(val_macro_f1)

    current_lr = optimizer.param_groups[0]["lr"]

    print(f"\nEpoch [{epoch + 1}/{EPOCHS}]")

    print(f"Training Loss: {train_loss:.4f}")
    print(f"Training Accuracy: {train_accuracy:.2f}%")

    print(f"Validation Accuracy: {val_accuracy * 100:.2f}%")
    print(f"Validation Macro F1: {val_macro_f1:.4f}")

    print(f"Learning Rate: {current_lr:.6f}")

    # Save best model based on validation macro F1
    if val_macro_f1 > best_val_f1:

        best_val_f1 = val_macro_f1

        epochs_without_improvement = 0

        torch.save({
            "model_state_dict": model.state_dict(),
            "class_names": class_names,
            "image_size": 224,
            "best_val_macro_f1": best_val_f1
        }, MODEL_PATH)

        print("Best Version 2 model saved!")

    else:

        epochs_without_improvement += 1

    # Early stopping
    if epochs_without_improvement >= PATIENCE:

        print("\nEarly stopping triggered.")
        break


# =====================================
# 8. TRAINING COMPLETED
# =====================================

print("\n===== CNN VERSION 2 COMPLETED =====")

print("Best validation Macro F1:", round(best_val_f1, 4))

print("Saved model:", MODEL_PATH)
