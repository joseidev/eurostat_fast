from fastapi import APIRouter, Depends
from typing import List
from app.schemas.parameter_response import ParameterResponse
from app.repositories.repository_provider import get_parameter_repository
from app.repositories.parameter_repository import ParameterRepository

router = APIRouter()


@router.get("/parameter", response_model=List[ParameterResponse])
async def read_parameters(
    parameter_repository: ParameterRepository = Depends(get_parameter_repository)
):
    parameters = await parameter_repository.get_parameters_with_values()
    return parameters


@router.get("/parameter/{parameter_code}", response_model=ParameterResponse)
async def read_parameter_by_code(
    parameter_code: str,
    parameter_repository: ParameterRepository = Depends(get_parameter_repository)
):
    parameter = await parameter_repository.get_parameter_by_code(parameter_code)
    if parameter is None:
        raise HTTPException(status_code=404, detail="Parameter not found")
    return parameter