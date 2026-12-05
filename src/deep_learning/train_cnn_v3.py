
from pathlib import Path

import torch
from torch import nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import ReduceLROnPlateau

from torch.utils.data import DataLoader, WeightedRandomSampler
from torchvision import datasets, transforms

from cnn_model import LungCancerCNN


# ==========================================
# 1. PROJECT PATHS AND CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRAIN_DIR = (
    PROJECT_ROOT
    / "datasets"
    / "ct-scans"
    / "processed"
    / "train"
)

VAL_DIR = (
    PROJECT_ROOT
    / "datasets"
    / "ct-scans"
    / "processed"
    / "validation"
)

MODEL_DIR = PROJECT_ROOT / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

CHECKPOINT_PATH = MODEL_DIR / "cnn_v3_best.pth"


IMAGE_SIZE = 224
BATCH_SIZE = 16
EPOCHS = 25

LEARNING_RATE = 0.0003
PATIENCE = 5

SEED = 42

torch.manual_seed(SEED)

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


print("\n===== CNN VERSION 3 =====")

print("Device:", device)

if device.type == "cuda":
    print("GPU:", torch.cuda.get_device_name(0))


# ==========================================
# 2. IMAGE TRANSFORMATIONS
# ==========================================

train_transform = transforms.Compose([

    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.RandomAffine(
        degrees=5,
        translate=(0.03, 0.03),
        scale=(0.97, 1.03)
    ),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

])


val_transform = transforms.Compose([

    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),

    transforms.ToTensor(),

    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )

])


# ==========================================
# 3. LOAD DATASETS
# ==========================================

train_dataset = datasets.ImageFolder(
    TRAIN_DIR,
    transform=train_transform
)

val_dataset = datasets.ImageFolder(
    VAL_DIR,
    transform=val_transform
)

class_names = train_dataset.classes

num_classes = len(class_names)


print("\n===== DATASET INFORMATION =====")

print("Classes:", class_names)

print("Training images:", len(train_dataset))

print("Validation images:", len(val_dataset))


if val_dataset.classes != class_names:

    raise ValueError(
        "Training and validation class names do not match!"
    )


# ==========================================
# 4. CHECK CLASS DISTRIBUTION
# ==========================================

targets = torch.tensor(train_dataset.targets)

class_counts = torch.bincount(
    targets,
    minlength=num_classes
)

print("\n===== TRAINING CLASS DISTRIBUTION =====")

for index, class_name in enumerate(class_names):

    print(
        f"{class_name}: "
        f"{class_counts[index].item()}"
    )


# ==========================================
# 5. WEIGHTED RANDOM SAMPLER
# ==========================================

class_weights = 1.0 / class_counts.float()

sample_weights = class_weights[targets]

sampler = WeightedRandomSampler(

    weights=sample_weights,

    num_samples=len(train_dataset),

    replacement=True,

    generator=torch.Generator().manual_seed(SEED)

)


train_loader = DataLoader(

    train_dataset,

    batch_size=BATCH_SIZE,

    sampler=sampler,

    num_workers=0,

    pin_memory=(device.type == "cuda")

)


val_loader = DataLoader(

    val_dataset,

    batch_size=BATCH_SIZE,

    shuffle=False,

    num_workers=0,

    pin_memory=(device.type == "cuda")

)


# ==========================================
# 6. INITIALIZE CNN MODEL
# ==========================================

model = LungCancerCNN(
    num_classes=num_classes
).to(device)


# Normal CrossEntropy because sampler handles
# the class imbalance.

criterion = nn.CrossEntropyLoss()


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


# ==========================================
# 7. VALIDATION FUNCTION
# ==========================================

def validate_model():

    model.eval()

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


    # Confusion matrix
    # Rows = Actual classes
    # Columns = Predicted classes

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


    # Calculate class-wise precision,
    # recall and F1 score

    f1_scores = []

    class_metrics = []


    for class_index in range(num_classes):

        true_positive = matrix[
            class_index,
            class_index
        ].item()


        false_positive = (
            matrix[:, class_index].sum().item()
            - true_positive
        )


        false_negative = (
            matrix[class_index, :].sum().item()
            - true_positive
        )


        precision = (

            true_positive /
            (true_positive + false_positive)

            if (true_positive + false_positive) > 0
            else 0

        )


        recall = (

            true_positive /
            (true_positive + false_negative)

            if (true_positive + false_negative) > 0
            else 0

        )


        f1 = (

            2 * precision * recall /
            (precision + recall)

            if (precision + recall) > 0
            else 0

        )


        f1_scores.append(f1)

        class_metrics.append({

            "precision": precision,

            "recall": recall,

            "f1": f1

        })


    # Overall accuracy

    correct = sum(

        predicted == actual

        for actual, predicted in zip(
            all_labels,
            all_predictions
        )

    )


    accuracy = correct / len(all_labels)


    # Macro F1

    macro_f1 = sum(f1_scores) / num_classes


    return (
        accuracy,
        macro_f1,
        matrix,
        class_metrics
    )


# ==========================================
# 8. TRAINING LOOP
# ==========================================

best_macro_f1 = -1.0

epochs_without_improvement = 0


for epoch in range(EPOCHS):

    model.train()

    running_loss = 0.0

    correct = 0

    total = 0


    for images, labels in train_loader:

        images = images.to(device)

        labels = labels.to(device)


        # Clear previous gradients

        optimizer.zero_grad()


        # Forward propagation

        outputs = model(images)


        # Calculate loss

        loss = criterion(
            outputs,
            labels
        )


        # Backpropagation

        loss.backward()


        # Update model parameters

        optimizer.step()


        running_loss += (
            loss.item() * images.size(0)
        )


        predictions = torch.argmax(
            outputs,
            dim=1
        )


        correct += (
            predictions == labels
        ).sum().item()


        total += labels.size(0)


    # Training metrics

    train_loss = running_loss / total

    train_accuracy = (
        100 * correct / total
    )


    # Validation

    (
        val_accuracy,
        val_macro_f1,
        matrix,
        class_metrics
    ) = validate_model()


    scheduler.step(val_macro_f1)

    current_lr = optimizer.param_groups[0]["lr"]


    # Print epoch results

    print(
        f"\nEpoch [{epoch + 1}/{EPOCHS}]"
    )

    print(
        f"Training Loss: {train_loss:.4f}"
    )

    print(
        f"Training Accuracy: {train_accuracy:.2f}%"
    )

    print(
        f"Validation Accuracy: "
        f"{val_accuracy * 100:.2f}%"
    )

    print(
        f"Validation Macro F1: "
        f"{val_macro_f1:.4f}"
    )

    print(
        f"Learning Rate: {current_lr:.6f}"
    )


    # Save best model

    if val_macro_f1 > best_macro_f1:

        best_macro_f1 = val_macro_f1

        epochs_without_improvement = 0


        torch.save({

            "epoch": epoch + 1,

            "model_state_dict": model.state_dict(),

            "class_names": class_names,

            "best_val_macro_f1": best_macro_f1,

            "image_size": IMAGE_SIZE

        }, CHECKPOINT_PATH)


        print("\nBest model saved!")


    else:

        epochs_without_improvement += 1


    # Early stopping

    if epochs_without_improvement >= PATIENCE:

        print("\nEarly stopping triggered.")

        break


# ==========================================
# 9. FINAL TRAINING SUMMARY
# ==========================================

print("\n===== CNN VERSION 3 COMPLETED =====")

print(
    "Best Validation Macro F1:",
    round(best_macro_f1, 4)
)

print(
    "Saved Model:",
    CHECKPOINT_PATH
)

print("\nTraining completed successfully!")
