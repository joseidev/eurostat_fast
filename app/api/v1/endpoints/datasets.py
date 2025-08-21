from fastapi import APIRouter, Depends, HTTPException
from app.clients.eurostat import EurostatClient
from app.schemas.dataset_response import DatasetResponse
from app.repositories.repository_provider import get_dataset_repository
from app.repositories.dataset_repository import DatasetRepository

router = APIRouter()
client = EurostatClient()

@router.get("/data/{dataset_code}")
def get_code_toc(dataset_code: str):
    try:
        return client.get_toc(dataset_code)
    except ValueError as e:
        raise HTTPException(status_code=404, detail={"message": str(e), "application_error_code": 800})

@router.get("/metadata/{code}")
async def read_metadata_by_code(
    code: str,
    dataset_repository: DatasetRepository = Depends(get_dataset_repository)
):
    dataset = await dataset_repository.get_by_code(code)
    if dataset is None:
        raise HTTPException(status_code=404, detail={"message": "Dataset not found", "application_error_code": 801})
    return DatasetResponse.from_orm(dataset)

@router.get("/metadata")
async def read_metadata(
    dataset_repository: DatasetRepository = Depends(get_dataset_repository)
):
    datasets = await dataset_repository.get_all()
    if datasets is None:
        raise HTTPException(status_code=404, detail={"message": "Dataset not found", "application_error_code": 801})
    return [DatasetResponse.from_orm(dataset) for dataset in datasets]