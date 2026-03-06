from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.schemas import counter as counter_schemas
from app.schemas import item as item_schemas
from app import crud


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Incrementor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "Incrementor API is running"}

@app.post("/counters/", response_model=counter_schemas.Counter)
def create_counter(counter: counter_schemas.CounterCreate, db: Session = Depends(get_db)):
    return crud.create_counter(db=db, counter=counter)

@app.get("/counters/{counter_id}", response_model=counter_schemas.Counter)
def get_counter(counter_id: int, db: Session = Depends(get_db)):
    db_counter = crud.get_counter(db, counter_id=counter_id)
    if db_counter is None:
        raise HTTPException(status_code=404, detail="Counter not found")
    
    total = sum(item.value for item in db_counter.items)
    
    return {**db_counter.__dict__, "items": db_counter.items, "total_value": total}

@app.post("/counters/{counter_id}/items/", response_model=item_schemas.Item)
def create_item_for_counter(
    counter_id: int, item: item_schemas.ItemCreate, db: Session = Depends(get_db)
):
    return crud.create_counter_item(db=db, item=item, counter_id=counter_id)

@app.patch("/items/{item_id}/increment")
def increment_item(item_id: int, db: Session = Depends(get_db)):
    return crud.update_item_value(db, item_id=item_id, amount=1)

@app.patch("/items/{item_id}/decrement")
def decrement_item(item_id: int, db: Session = Depends(get_db)):
    return crud.update_item_value(db, item_id=item_id, amount=-1)