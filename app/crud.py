from sqlmodel import Session, select
from .models import Item

def crear_item(session: Session, item: Item) -> Item:
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

def obtener_item_por_id(session: Session, item_id: int):
    statement = select(Item).where(Item.id == item_id)
    return session.exec(statement).first()
