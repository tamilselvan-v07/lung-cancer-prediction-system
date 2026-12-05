
from pathlib import Path

import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from cnn_model import LungCancerCNN


# -------------------------------
# 1. Configuration
# -------------------------------

DATA_DIR = Path("datasets/ct-scans/processed")
MODEL_DIR = Path("models")

MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "cnn_best.pth"

BATCH_SIZE = 16
EPOCHS = 15
LEARNING_RATE = 0.001
PATIENCE = 4

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("===== CNN TRAINING =====")
print("Device:", device)


# -------------------------------
# 2. Image transformations
# -------------------------------

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# -------------------------------
# 3. Load datasets
# -------------------------------

train_dataset = datasets.ImageFolder(
    DATA_DIR / "train",
    transform=transform
)

val_dataset = datasets.ImageFolder(
    DATA_DIR / "validation",
    transform=transform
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

print("\nClasses:", class_names)
print("Training images:", len(train_dataset))
print("Validation images:", len(val_dataset))


# -------------------------------
# 4. Calculate class weights
# -------------------------------

class_counts = torch.bincount(
    torch.tensor(train_dataset.targets),
    minlength=len(class_names)
).float()

class_weights = (
    len(train_dataset) / (len(class_names) * class_counts)
)

class_weights = class_weights.to(device)

print("\nTraining class counts:", class_counts.tolist())
print("Class weights:", class_weights.cpu().tolist())


# -------------------------------
# 5. Initialize CNN
# -------------------------------

model = LungCancerCNN(
    num_classes=len(class_names)
).to(device)

criterion = nn.CrossEntropyLoss(
    weight=class_weights
)

optimizer = AdamW(
    model.parameters(),
    lr=LEARNING_RATE
)


# -------------------------------
# 6. Training loop
# -------------------------------

best_val_loss = float("inf")
epochs_without_improvement = 0

for epoch in range(EPOCHS):

    # Training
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
    train_accuracy = 100 * train_correct / train_total

    # Validation
    model.eval()

    val_loss = 0.0
    val_correct = 0
    val_total = 0

    with torch.no_grad():

        for images, labels in val_loader:

            images = images.to(device, non_blocking=True)
            labels = labels.to(device, non_blocking=True)

            outputs = model(images)
            loss = criterion(outputs, labels)

            val_loss += loss.item() * labels.size(0)

            predictions = outputs.argmax(dim=1)

            val_correct += (
                predictions == labels
            ).sum().item()

            val_total += labels.size(0)

    val_loss /= val_total
    val_accuracy = 100 * val_correct / val_total

    print(f"\nEpoch [{epoch + 1}/{EPOCHS}]")
    print(f"Training Loss:   {train_loss:.4f}")
    print(f"Training Acc:    {train_accuracy:.2f}%")
    print(f"Validation Loss: {val_loss:.4f}")
    print(f"Validation Acc:  {val_accuracy:.2f}%")

    # Save the best model using validation loss
    if val_loss < best_val_loss:

        best_val_loss = val_loss
        epochs_without_improvement = 0

        torch.save({
            "model_state_dict": model.state_dict(),
            "class_names": class_names,
            "image_size": 224
        }, MODEL_PATH)

        print("Best model saved!")

    else:
        epochs_without_improvement += 1

    # Early stopping
    if epochs_without_improvement >= PATIENCE:

        print("\nEarly stopping triggered.")
        break


print("\n===== TRAINING COMPLETED =====")
print("Best validation loss:", round(best_val_loss, 4))
print("Saved model:", MODEL_PATH)
