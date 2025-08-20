from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

def custom_http_exception_handler(request: Request, exc: HTTPException):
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