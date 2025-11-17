from fastapi import FastAPI
from .api.rutas import router as api_router
from .db import init_db
from .errors import manejador_errores_validacion, manejador_http_exception
from fastapi.exceptions import RequestValidationError
from fastapi import HTTPException

app = FastAPI(title="API ejemplo - FastAPI + Docker + CI")

app.add_exception_handler(RequestValidationError, manejador_errores_validacion)
app.add_exception_handler(HTTPException, manejador_http_exception)

app.include_router(api_router)

@app.on_event('startup')
def startup():
    init_db()

@app.get('/')
def raiz():
    return {"mensaje": "Bienvenido a la API - /docs para documentación"}
