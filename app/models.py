from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(index=True)
    descripcion: Optional[str] = None
    precio: float
    creado_en: datetime = Field(default_factory=datetime.utcnow)
