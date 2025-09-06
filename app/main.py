import json
from typing import Union
import asyncio
from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
from app.db.session import engine
from app.db.base import Base
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import custom_http_exception_handler
from app.core.auth import verify_api_key
from app.api.v1.routes import router as v1_router

app = FastAPI()
app.include_router(v1_router, dependencies=[Depends(verify_api_key)])
app.add_exception_handler(HTTPException, custom_http_exception_handler)

# Inicializar la base de datos al arrancar
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)