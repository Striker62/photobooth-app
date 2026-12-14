import subprocess
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/clock", tags=["clock"])


class ClockUpdate(BaseModel):
    time: datetime


@router.get("")
def current_time():
    return {"time": datetime.now().astimezone().isoformat()}


@router.put("")
def set_time(update: ClockUpdate):
    if update.time.tzinfo is None or not 2020 <= update.time.year <= 2100:
        raise HTTPException(422, "Datum mit Zeitzone zwischen 2020 und 2100 angeben.")
    value = update.time.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    try:
        for args in (("set-ntp", "false"), ("set-time", value)):
            result = subprocess.run(
                ["sudo", "-n", "/usr/bin/timedatectl", *args],
                capture_output=True, text=True, timeout=10,
            )
            if result.returncode:
                raise HTTPException(503, "Zeit konnte nicht gesetzt werden. timedatectl-Freigabe auf dem Pi prüfen.")
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise HTTPException(503, "Zeitdienst ist nicht erreichbar.") from exc
    return current_time()
