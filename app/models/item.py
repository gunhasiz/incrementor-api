from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    value = Column(Integer, default=0)
    counter_id = Column(Integer, ForeignKey("counters.id"))
    parent_counter = relationship("Counter", back_populates="items")