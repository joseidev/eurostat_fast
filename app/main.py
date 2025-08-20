import json
from typing import Union
import asyncio
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from .database import async_session, Base, engine
from sqlalchemy.ext.asyncio import AsyncSession

from .eurostat_requester.requester import EurostatRequester

app = FastAPI()
eurostat_requester = EurostatRequester()

async def get_db():
    async with async_session() as session:
        yield session

# Inicializar la base de datos al arrancar
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Custom exception handler
@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict) and "application_error_code" in exc.detail:
        application_error_code = exc.detail["application_error_code"]
        message = exc.detail.get("message", "")
    else:
        application_error_code = 1000  # default application code
        message = exc.detail
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": application_error_code,
            "error_message": message,
        },
    )

@app.get("/v1/data/{dataset_code}")
def get_code_toc(dataset_code: str, geo: Union[str, None] = None):
    try:
        toc = eurostat_requester.get_toc(dataset_code)    
        return toc
    except ValueError as e:
        raise HTTPException(status_code=404, detail={"message": str(e), "application_error_code": 800})