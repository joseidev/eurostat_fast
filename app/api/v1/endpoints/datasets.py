from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from app.schemas.dataset_response import DatasetResponse
from app.repositories.repository_provider import get_dataset_repository
from app.repositories.dataset_repository import DatasetRepository
from app.servicies.service_provider import get_eurostat_data_service
from app.servicies.eurostat_data_service import EurostatDataService

router = APIRouter()

@router.get("/metadata")
async def read_metadata(
    dataset_repository: DatasetRepository = Depends(get_dataset_repository)
):
    datasets = await dataset_repository.get_all()
    if datasets is None:
        raise HTTPException(status_code=404, detail={"message": "Dataset not found", "application_error_code": 801})
    return [DatasetResponse.from_orm(dataset) for dataset in datasets]

@router.get("/metadata/{code}")
async def read_metadata_by_code(
    code: str,
    dataset_repository: DatasetRepository = Depends(get_dataset_repository)
):
    dataset = await dataset_repository.get_by_code(code)
    if dataset is None:
        raise HTTPException(status_code=404, detail={"message": "Dataset not found", "application_error_code": 801})
    return DatasetResponse.from_orm(dataset)

@router.get("/data/{dataset_code}")
async def read_data(
    dataset_code: str,
    geo: Optional[str] = Query(None),
    eurostat_service: EurostatDataService = Depends(get_eurostat_data_service)
):
    query_params: dict = {}
    if geo:
        query_params["geo"] = geo
    try:
        result = await eurostat_service.get_data(dataset_code, query_params)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail={"message": str(e), "application_error_code": 800})


@router.get("/parameter")
async def read_parameter():
    return {"result": "It should return all parameters and values"}

@router.get("/parameter/{parameter_code}")
async def read_parameter_by_code(
    parameter_code: str
):
    return {"parameter_code": parameter_code}