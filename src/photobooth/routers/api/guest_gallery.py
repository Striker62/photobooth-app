from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/guest-gallery", tags=["guest gallery"])
admin_router = APIRouter(prefix="/guest-gallery", tags=["guest gallery"])
PRINT_ENABLED = Path.home() / ".local/state/photobooth/guest-gallery-print"


class GallerySettings(BaseModel):
    print_enabled: bool


@router.get("")
def settings():
    return {"print_enabled": PRINT_ENABLED.is_file()}


@admin_router.put("")
def save_settings(update: GallerySettings):
    try:
        PRINT_ENABLED.parent.mkdir(parents=True, exist_ok=True)
        if update.print_enabled:
            PRINT_ENABLED.touch()
        else:
            PRINT_ENABLED.unlink(missing_ok=True)
    except OSError as exc:
        raise HTTPException(503, "Gästegalerie-Einstellung konnte nicht gespeichert werden.") from exc
    return settings()
