import tempfile
from pathlib import Path

from PIL import Image, ImageOps


def prepare_selphy_photo(source: Path) -> Path:
    """Fit a phone image onto a landscape 3:2 sheet with white margins."""
    with Image.open(source) as image:
        photo = ImageOps.exif_transpose(image).convert("RGB")
        if photo.height > photo.width:
            photo = photo.transpose(Image.Transpose.ROTATE_90)
        fitted = ImageOps.contain(photo, (1800, 1200), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (1800, 1200), "white")
        canvas.paste(fitted, ((1800 - fitted.width) // 2, (1200 - fitted.height) // 2))
        with tempfile.NamedTemporaryFile(suffix=".jpg", prefix="photobooth-print-", delete=False) as output:
            path = Path(output.name)
        try:
            canvas.save(path, quality=95, dpi=(300, 300))
        except Exception:
            path.unlink(missing_ok=True)
            raise
        finally:
            canvas.close()
            fitted.close()
            photo.close()
        return path
