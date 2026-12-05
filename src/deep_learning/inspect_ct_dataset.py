
from pathlib import Path
from zipfile import ZipFile
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]

ZIP_PATH = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "The IQ-OTHNCCD lung cancer dataset.zip"
)

with ZipFile(ZIP_PATH, "r") as outer_zip:

    nested_zips = [
        item for item in outer_zip.infolist()
        if item.filename.lower().endswith(".zip")
    ]

    if not nested_zips:
        print("No nested ZIP found!")
    else:
        for nested in nested_zips:
            print("Nested ZIP:", nested.filename)
            print("Nested ZIP size:", nested.file_size)

            # Read nested ZIP directly from memory
            with outer_zip.open(nested) as nested_file:
                with ZipFile(nested_file, "r") as inner_zip:

                    files = [
                        item for item in inner_zip.infolist()
                        if not item.is_dir()
                    ]

                    print("\nTotal inner files:", len(files))

                    extensions = Counter(
                        Path(item.filename).suffix.lower()
                        for item in files
                    )

                    print("\nFile formats:")
                    for ext, count in extensions.most_common():
                        print(f"{ext or '[no extension]'}: {count}")

                    image_extensions = {
                        ".jpg", ".jpeg", ".png",
                        ".bmp", ".tif", ".tiff"
                    }

                    category_counts = Counter()

                    for item in files:
                        path = Path(item.filename)

                        if path.suffix.lower() in image_extensions:
                            category_counts[path.parent.name] += 1

                    print("\nImages per category:")
                    for category, count in sorted(category_counts.items()):
                        print(f"{category}: {count}")

                    print(
                        "\nTotal images:",
                        sum(category_counts.values())
                    )

print("\nNested ZIP inspection completed!")
