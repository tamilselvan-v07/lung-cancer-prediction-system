
from pathlib import Path
from PIL import Image
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "extracted" / "The IQ-OTHNCCD lung cancer dataset"
)

image_extensions = {".jpg", ".jpeg", ".png"}

dimension_counts = Counter()
mode_counts = Counter()
format_counts = Counter()

total_images = 0
corrupted_images = []

for image_path in DATA_DIR.rglob("*"):

    if image_path.suffix.lower() not in image_extensions:
        continue

    try:
        with Image.open(image_path) as img:
            img.verify()

        # Reopen after verification
        with Image.open(image_path) as img:
            dimension_counts[img.size] += 1
            mode_counts[img.mode] += 1
            format_counts[img.format] += 1

        total_images += 1

    except Exception as error:
        corrupted_images.append(image_path.name)
        print("Problem:", image_path.name, error)

print("\n===== CT IMAGE ANALYSIS =====")

print("\nTotal valid images:", total_images)

print("\nImage dimensions:")
for size, count in dimension_counts.most_common():
    print(f"{size}: {count}")

print("\nImage modes:")
for mode, count in mode_counts.items():
    print(f"{mode}: {count}")

print("\nImage formats:")
for fmt, count in format_counts.items():
    print(f"{fmt}: {count}")

print("\nCorrupted images:", len(corrupted_images))

print("\nAnalysis completed!")
