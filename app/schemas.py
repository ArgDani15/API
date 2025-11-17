from pydantic import BaseModel, Field, condecimal
from typing import Optional
from datetime import datetime

class ItemCrear(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    descripcion: Optional[str] = Field(None, max_length=500)
    precio: condecimal(gt=0)

class ItemLeer(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    precio: float
    creado_en: datetime   # <-- cambiar a datetime

    class Config:
        orm_mode = True
