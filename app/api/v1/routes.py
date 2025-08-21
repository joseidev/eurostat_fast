from fastapi import APIRouter
from .endpoints import datasets

router = APIRouter(prefix="/v1")

# Include dataset routes
router.include_router(datasets.router, prefix="/datasets", tags=["datasets"])