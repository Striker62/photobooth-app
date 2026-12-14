import json
from pathlib import Path
from threading import Lock

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .clock import boot_id

router = APIRouter(prefix="/event-preparation", tags=["event preparation"])
STATE = Path.home() / ".local/state/photobooth/event-preparation.json"
lock = Lock()
DEFAULT_TEXT = """1. Datum und Uhrzeit der Box prüfen und bei Bedarf vom Handy oder PC übernehmen.
2. Hintergrund aufspannen, Kamera ausrichten und die Standlinie der Gäste markieren.
3. Beleuchtung und Lichtprofil prüfen. Ein Testfoto mit einer Person aufnehmen.
4. Selphy einschalten, Papier und Farbband prüfen und das Testfoto drucken.
5. Bluetooth-Buzzer verbinden und Foto- sowie Videotaste testen.
6. Telefon abheben, Ansage und eine kurze Audioaufnahme testen.
7. Videogruß mit Ton aufnehmen und im Mediengästebuch prüfen.
8. Falls genutzt, Sprachauslöser testen.
9. Testaufnahmen bei Bedarf löschen und die Gästeansicht öffnen."""


class PreparationText(BaseModel):
    text: str = Field(max_length=20000)


class PreparationDone(BaseModel):
    boot: str = Field(max_length=100)


def read_state():
    try:
        value = json.loads(STATE.read_text(encoding="utf-8"))
        if not isinstance(value, dict) or not isinstance(value.get("text"), str):
            raise ValueError("Invalid event preparation state")
        return value
    except FileNotFoundError:
        return {"text": DEFAULT_TEXT, "confirmed_boot": ""}


def write_state(value):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    temporary = STATE.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    temporary.replace(STATE)


def response(value):
    boot = boot_id()
    return {"text": value["text"], "boot": boot, "done": value.get("confirmed_boot") == boot}


@router.get("")
def get_preparation():
    try:
        with lock:
            return response(read_state())
    except (OSError, ValueError) as exc:
        raise HTTPException(503, "Event-Hinweise konnten nicht geladen werden.") from exc


@router.put("")
def save_preparation(update: PreparationText):
    try:
        with lock:
            value = read_state()
            value["text"] = update.text
            write_state(value)
            return response(value)
    except (OSError, ValueError) as exc:
        raise HTTPException(503, "Event-Hinweise konnten nicht gespeichert werden.") from exc


@router.post("/done")
def confirm_preparation(update: PreparationDone):
    try:
        with lock:
            if update.boot != boot_id():
                raise HTTPException(409, "Die Box wurde neu gestartet. Hinweise erneut öffnen.")
            value = read_state()
            value["confirmed_boot"] = update.boot
            write_state(value)
            return response(value)
    except (OSError, ValueError) as exc:
        raise HTTPException(503, "Bestätigung konnte nicht gespeichert werden.") from exc
