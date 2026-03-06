from pydantic import BaseModel
from typing import List

from .item import Item

class CounterBase(BaseModel):
    title: str

class CounterCreate(CounterBase):
    pass

class Counter(CounterBase):
    id: int
    items: List[Item] = []
    total_value: int = 0

    class Config:
        from_attributes = True