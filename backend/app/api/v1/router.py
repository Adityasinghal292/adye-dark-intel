"""Aggregate v1 router."""
from fastapi import APIRouter

from app.api.v1 import (auth, api_keys, search, iocs, cves, cases, dashboard,
                        exports, admin, autocomplete, bookmarks)

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(api_keys.router)
api_router.include_router(search.router)
api_router.include_router(autocomplete.router)
api_router.include_router(iocs.router)
api_router.include_router(cves.router)
api_router.include_router(cases.router)
api_router.include_router(dashboard.router)
api_router.include_router(exports.router)
api_router.include_router(admin.router)
api_router.include_router(bookmarks.router)
