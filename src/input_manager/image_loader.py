from pathlib import Path
from PIL import Image, ImageOps


SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp"}


def load_image(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError("Unsupported image format.")

    with Image.open(path) as image:
        image = ImageOps.exif_transpose(image)
        image.load()

        return image.convert("RGB").copy()


def get_image_info(file_path):
    image = load_image(file_path)

    return {
        "filename": Path(file_path).name,
        "width": image.width,
        "height": image.height,
        "mode": image.mode
    }
