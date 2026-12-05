
from pathlib import Path
from PIL import Image, ImageDraw
import re

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = (
    ROOT / "datasets" / "ct-scans" / "raw"
    / "extracted" / "The IQ-OTHNCCD lung cancer dataset"
)

OUTPUT_PATH = ROOT / "reports" / "ct_sample_grid.jpg"

categories = [
    "Normal cases",
    "Bengin cases",
    "Malignant cases"
]

def natural_sort(path):
    numbers = re.findall(r"\d+", path.stem)
    return int(numbers[-1]) if numbers else 0

# Contact sheet settings
columns = 4
image_width = 240
image_height = 240
label_height = 35

rows = len(categories)
sheet = Image.new(
    "RGB",
    (
        columns * image_width,
        rows * (image_height + label_height)
    ),
    "white"
)

draw = ImageDraw.Draw(sheet)

for row, category in enumerate(categories):

    folder = DATA_DIR / category

    images = sorted(
        folder.glob("*.jpg"),
        key=natural_sort
    )

    # Select four evenly spaced samples
    selected = [
        images[round(i * (len(images) - 1) / 3)]
        for i in range(4)
    ]

    for col, image_path in enumerate(selected):

        with Image.open(image_path) as img:
            img = img.convert("RGB")
            img.thumbnail((image_width - 10, image_height - 10))

            x = col * image_width
            y = row * (image_height + label_height)

            paste_x = x + (image_width - img.width) // 2
            paste_y = y + (image_height - img.height) // 2

            sheet.paste(img, (paste_x, paste_y))

            draw.text(
                (x + 5, y + image_height),
                f"{category} | {image_path.name}",
                fill="black"
            )

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
sheet.save(OUTPUT_PATH)

print("Contact sheet created!")
print("Location:", OUTPUT_PATH)
