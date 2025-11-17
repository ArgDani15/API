from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from ..schemas import ItemCrear, ItemLeer
from ..models import Item
from ..crud import crear_item, obtener_item_por_id

router = APIRouter()

@router.get('/health')
def health():
    return {"status": "ok", "mensaje": "Servicio arriba"}

@router.post('/items', response_model=ItemLeer, status_code=201)
def crear_item_endpoint(payload: ItemCrear, session: Session = Depends(get_session)):
    modelo = Item(nombre=payload.nombre, descripcion=payload.descripcion, precio=float(payload.precio))
    return crear_item(session, modelo)

@router.get('/items/{item_id}', response_model=ItemLeer)
def obtener_item_endpoint(item_id: int, session: Session = Depends(get_session)):
    item = obtener_item_por_id(session, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return item
