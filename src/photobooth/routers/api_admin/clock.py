import subprocess
from datetime import datetime, timezone
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/clock", tags=["clock"])
CONFIRMED_BOOT = Path.home() / ".local/state/photobooth/clock-boot"


def boot_id():
    return Path("/proc/sys/kernel/random/boot_id").read_text().strip()


class ClockUpdate(BaseModel):
    time: datetime


@router.get("")
def current_time():
    confirmed = False
    try:
        confirmed = CONFIRMED_BOOT.read_text().strip() == boot_id()
    except OSError:
        pass
    if not confirmed:
        try:
            result = subprocess.run(
                ["/usr/bin/timedatectl", "show", "--property=NTPSynchronized", "--value"],
                capture_output=True, text=True, timeout=3,
            )
            confirmed = result.returncode == 0 and result.stdout.strip() == "yes"
        except (OSError, subprocess.TimeoutExpired):
            pass
    return {"time": datetime.now().astimezone().isoformat(), "confirmed": confirmed}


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
    try:
        CONFIRMED_BOOT.parent.mkdir(parents=True, exist_ok=True)
        temporary = CONFIRMED_BOOT.with_suffix(".tmp")
        temporary.write_text(boot_id())
        temporary.replace(CONFIRMED_BOOT)
    except OSError as exc:
        raise HTTPException(503, "Zeit gesetzt, Bestätigung konnte nicht gespeichert werden.") from exc
    return current_time()
