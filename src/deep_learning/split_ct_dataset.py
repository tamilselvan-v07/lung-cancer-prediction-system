
from pathlib import Path
from collections import Counter
import shutil

import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[2]

SOURCE_DIR = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "extracted" / "The IQ-OTHNCCD lung cancer dataset"
)

OUTPUT_DIR = ROOT / "datasets" / "ct-scans" / "processed"

CATEGORIES = {
    "Normal cases": "Normal",
    "Bengin cases": "Benign",
    "Malignant cases": "Malignant"
}

# Collect image paths and labels
image_paths = []
labels = []

for folder_name, label in CATEGORIES.items():

    folder = SOURCE_DIR / folder_name

    images = sorted(folder.glob("*.jpg"))

    for image in images:
        image_paths.append(image)
        labels.append(label)

print("Total images:", len(image_paths))

# First split: 70% training, 30% temporary
train_paths, temp_paths, train_labels, temp_labels = (
    train_test_split(
        image_paths,
        labels,
        test_size=0.30,
        random_state=42,
        stratify=labels
    )
)

# Second split: 15% validation, 15% testing
val_paths, test_paths, val_labels, test_labels = (
    train_test_split(
        temp_paths,
        temp_labels,
        test_size=0.50,
        random_state=42,
        stratify=temp_labels
    )
)

splits = {
    "train": (train_paths, train_labels),
    "validation": (val_paths, val_labels),
    "test": (test_paths, test_labels)
}

# Avoid accidentally mixing old split files
if OUTPUT_DIR.exists() and any(OUTPUT_DIR.iterdir()):
    raise FileExistsError(
        f"Output folder is not empty: {OUTPUT_DIR}\n"
        "Inspect or rename it before running this script again."
    )

manifest = []

# Create folders and copy images
for split_name, (paths, split_labels) in splits.items():

    for image_path, label in zip(paths, split_labels):

        destination = OUTPUT_DIR / split_name / label
        destination.mkdir(parents=True, exist_ok=True)

        shutil.copy2(
            image_path,
            destination / image_path.name
        )

        manifest.append({
            "split": split_name,
            "label": label,
            "image_path": str(
                (destination / image_path.name).relative_to(ROOT)
            ),
            "original_filename": image_path.name
        })

    print(f"\n{split_name.upper()}: {len(paths)} images")
    print(dict(Counter(split_labels)))

# Save a record of the split
manifest_path = OUTPUT_DIR / "split_manifest.csv"

pd.DataFrame(manifest).to_csv(
    manifest_path,
    index=False
)

print("\n===== DATASET SPLIT COMPLETED =====")
print("Training:", len(train_paths))
print("Validation:", len(val_paths))
print("Testing:", len(test_paths))
print("Total:", len(image_paths))
print("Manifest:", manifest_path)
print("\nDone!")
