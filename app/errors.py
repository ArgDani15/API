from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import HTTPException

async def manejador_errores_validacion(request: Request, exc: RequestValidationError):
    errores = []
    for err in exc.errors():
        errores.append({
            "loc": err.get("loc"),
            "msg": err.get("msg"),
            "type": err.get("type")
        })
    return JSONResponse(status_code=422, content={
        "status": 422,
        "detail": "Error de validación",
        "errors": errores
    })

async def manejador_http_exception(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={
        "status": exc.status_code,
        "detail": exc.detail
    })
