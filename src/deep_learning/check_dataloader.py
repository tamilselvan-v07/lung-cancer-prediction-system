
from pathlib import Path

import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

# Project dataset directory
DATA_DIR = Path("datasets/ct-scans/processed")

# Select GPU if available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print("===== CT DATA LOADER CHECK =====")
print("Device:", device)

# Image preprocessing
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Load datasets
train_dataset = datasets.ImageFolder(
    DATA_DIR / "train",
    transform=transform
)

val_dataset = datasets.ImageFolder(
    DATA_DIR / "validation",
    transform=transform
)

test_dataset = datasets.ImageFolder(
    DATA_DIR / "test",
    transform=transform
)

# Create DataLoaders
train_loader = DataLoader(
    train_dataset,
    batch_size=16,
    shuffle=True,
    num_workers=0,
    pin_memory=torch.cuda.is_available()
)

val_loader = DataLoader(
    val_dataset,
    batch_size=16,
    shuffle=False,
    num_workers=0,
    pin_memory=torch.cuda.is_available()
)

test_loader = DataLoader(
    test_dataset,
    batch_size=16,
    shuffle=False,
    num_workers=0,
    pin_memory=torch.cuda.is_available()
)

# Display dataset information
print("\nClasses:", train_dataset.classes)

print("\nDataset sizes:")
print("Training:", len(train_dataset))
print("Validation:", len(val_dataset))
print("Testing:", len(test_dataset))

# Check one training batch
images, labels = next(iter(train_loader))

print("\nBatch information:")
print("Image shape:", images.shape)
print("Label shape:", labels.shape)
print("Image data type:", images.dtype)
print("Labels:", labels[:10].tolist())

print("\nDataLoader check completed!")
