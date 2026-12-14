"""Example 2nd-level subpackage."""

from fastapi import APIRouter, Depends

from ..auth_dependencies_bearer import get_current_active_user
from ..api.guest_gallery import admin_router as guest_gallery_router
from . import auth, buzzer, clock, config, enumerate, event_preparation, files, guestbook, information, multicamera, printers, share, voice_test

__all__ = [
    "auth",
    "config",  # refers to the 'config.py' file
    "enumerate",
    "files",
    "information",
    "multicamera",
    "share",
]

router = APIRouter(prefix="/api/admin")
router.include_router(auth.router)
router.include_router(config.router, dependencies=[Depends(get_current_active_user)])
router.include_router(enumerate.router, dependencies=[Depends(get_current_active_user)])
router.include_router(files.router, dependencies=[Depends(get_current_active_user)])
router.include_router(information.router, dependencies=[Depends(get_current_active_user)])
router.include_router(multicamera.router, dependencies=[Depends(get_current_active_user)])
router.include_router(share.router, dependencies=[Depends(get_current_active_user)])
router.include_router(printers.router, dependencies=[Depends(get_current_active_user)])
router.include_router(buzzer.router, dependencies=[Depends(get_current_active_user)])
router.include_router(guestbook.router, dependencies=[Depends(get_current_active_user)])
router.include_router(voice_test.router, dependencies=[Depends(get_current_active_user)])
router.include_router(clock.router, dependencies=[Depends(get_current_active_user)])
router.include_router(event_preparation.router, dependencies=[Depends(get_current_active_user)])
router.include_router(guest_gallery_router, dependencies=[Depends(get_current_active_user)])
