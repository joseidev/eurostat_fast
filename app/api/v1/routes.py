from fastapi import APIRouter
from .endpoints import datasets
from .endpoints import parameters

router = APIRouter(prefix="/v1")

# Include dataset routes
router.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
router.include_router(parameters.router, tags=["parameter"])