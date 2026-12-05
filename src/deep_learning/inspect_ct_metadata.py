
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "extracted" / "The IQ-OTHNCCD lung cancer dataset"
)

print("===== CT DATASET METADATA INSPECTION =====")

# Display category folders and sample filenames
for folder in sorted(DATA_DIR.iterdir()):

    if folder.is_dir():
        images = list(folder.glob("*.jpg"))

        print(f"\nCategory: {folder.name}")
        print("Image count:", len(images))
        print("Sample filenames:")

        for image in images[:5]:
            print(" -", image.name)

# Find and inspect TXT files
txt_files = list(DATA_DIR.rglob("*.txt"))

for txt_file in txt_files:
    print("\nMetadata file:", txt_file.name)

    try:
        content = txt_file.read_text(
            encoding="utf-8",
            errors="replace"
        )

        print("\nMetadata contents:")
        print(content[:5000])

    except OSError as error:
        print("Could not read metadata:", error)

print("\nInspection completed!")
