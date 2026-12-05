
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]

OUTER_ZIP = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "The IQ-OTHNCCD lung cancer dataset.zip"
)

OUTPUT_DIR = ROOT / "datasets" / "ct-scans" / "raw" / "extracted"

print("===== CT DATASET EXTRACTION =====")

with ZipFile(OUTER_ZIP, "r") as outer_zip:

    nested_zips = [
        item for item in outer_zip.infolist()
        if item.filename.lower().endswith(".zip")
    ]

    if len(nested_zips) != 1:
        raise ValueError(
            f"Expected one nested ZIP, found {len(nested_zips)}"
        )

    nested_zip = nested_zips[0]

    print("Found:", nested_zip.filename)

    with outer_zip.open(nested_zip) as nested_file:
        with ZipFile(nested_file, "r") as inner_zip:

            OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

            # Protect against unsafe archive paths
            for item in inner_zip.infolist():
                destination = (OUTPUT_DIR / item.filename).resolve()

                if not destination.is_relative_to(OUTPUT_DIR.resolve()):
                    raise ValueError(
                        f"Unsafe archive path: {item.filename}"
                    )

            inner_zip.extractall(OUTPUT_DIR)

            print("\nExtraction completed!")
            print("Extracted files:", len(inner_zip.infolist()))
            print("Output folder:", OUTPUT_DIR)

print("\nDone!")
