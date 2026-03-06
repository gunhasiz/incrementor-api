from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.counter import Counter
from app.models.item import Item
from app.schemas import counter as counter_schemas
from app.schemas import item as item_schemas

def get_counter(db: Session, counter_id: int) -> Counter | None:
    return db.query(Counter).filter(Counter.id == counter_id).first()

def get_counters(db: Session, skip: int = 0, limit: int = 100) -> counter_schemas.List[Counter]:
    return db.query(Counter).offset(skip).limit(limit).all()

def create_counter(db: Session, counter: counter_schemas.CounterCreate) -> Counter:
    db_counter = Counter(title=counter.title)
    db.add(db_counter)
    db.commit()
    db.refresh(db_counter)
    return db_counter

def create_counter_item(db: Session, item: item_schemas.ItemCreate, counter_id: int) -> Item:
    db_item = Item(**item.model_dump(), counter_id=counter_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_item_value(db: Session, item_id: int, amount: int) -> Item | None:
    db.query(Item).filter(Item.id == item_id).update({"value": Item.value + amount})
    db.commit()
    return db.query(Item).filter(Item.id == item_id).first()

def delete_item(db: Session, item_id: int):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item

def get_total_sum(db: Session, counter_id: int) -> int:
    result = db.query(func.sum(Item.value)).filter(Item.counter_id == counter_id).scalar()
    return result if result is not None else 0