import logging
import shutil
import tempfile
from pathlib import Path
from threading import Lock
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Request
from PIL import Image, ImageOps, UnidentifiedImageError
from starlette.concurrency import run_in_threadpool

from ... import PATH_CAMERA_ORIGINAL, PATH_PROCESSED
from ...container import container
from ...database.models import Mediaitem
from ...services.config.groups.actions import SingleImageProcessing

router = APIRouter(prefix="/photo-upload", tags=["photo upload"])
logger = logging.getLogger(__name__)
upload_lock = Lock()
MAX_BYTES = 30 * 1024 * 1024
MAX_PIXELS = 50_000_000


def import_photo(source):
    from pillow_heif import register_heif_opener

    register_heif_opener(thumbnails=False)
    with Image.open(source) as image:
        if image.format not in ("JPEG", "MPO", "PNG", "HEIF"):
            raise HTTPException(422, f"Erkanntes Bildformat {image.format} wird nicht unterstützt. Bitte JPEG, PNG oder HEIC auswählen.")
        if image.width * image.height > MAX_PIXELS:
            raise HTTPException(422, f"Das Foto hat {image.width} × {image.height} Pixel und überschreitet 50 Megapixel.")
        image.load()
        oriented = ImageOps.exif_transpose(image)
        converted = oriented.convert("RGB")
        try:
            identifier = uuid4()
            name = f"upload_{identifier.hex}.jpg"
            original = Path(PATH_CAMERA_ORIGINAL) / name
            processed = Path(PATH_PROCESSED) / name
            item = Mediaitem(
                id=identifier, job_identifier=uuid4(), media_type="image",
                captured_original=original, processed=processed,
                pipeline_config=SingleImageProcessing().model_dump(mode="json"),
                show_in_gallery=True,
            )
            try:
                # Normalize rotation and format before publishing the database entry.
                converted.save(original, format="JPEG", quality=95, icc_profile=image.info.get("icc_profile"))
                shutil.copyfile(original, processed)
                container.mediacollection_service.add_item(item)
            except Exception:
                # Notifications can fail after commit. Keep a successfully imported image usable.
                try:
                    container.mediacollection_service.get_item(identifier, False)
                except FileNotFoundError:
                    original.unlink(missing_ok=True)
                    processed.unlink(missing_ok=True)
                    raise
                logger.exception("Photo imported but a gallery notification failed")
            return {"id": str(identifier)}
        finally:
            converted.close()
            if oriented is not image:
                oriented.close()


@router.post("", status_code=201)
async def upload_photo(request: Request):
    if not upload_lock.acquire(blocking=False):
        raise HTTPException(409, "Ein Foto wird gerade importiert. Bitte erneut versuchen.")
    try:
        with tempfile.TemporaryFile() as temporary:
            size = 0
            async for chunk in request.stream():
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, "Das Foto darf höchstens 30 MB groß sein.")
                temporary.write(chunk)
            if not size:
                raise HTTPException(422, "Keine Bilddatei empfangen.")
            temporary.seek(0)
            return await run_in_threadpool(import_photo, temporary)
    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as exc:
        logger.exception("Photo upload failed")
        raise HTTPException(422, "Foto konnte nicht importiert werden. Bitte eine andere Datei versuchen.") from exc
    finally:
        upload_lock.release()
