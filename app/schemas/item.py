from pydantic import BaseModel

class ItemBase(BaseModel):
    name: str
    value: int = 0

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int
    counter_id: int

    class Config:
        from_attributes = True