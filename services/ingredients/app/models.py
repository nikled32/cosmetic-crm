from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Ingredient(Base):
    __tablename__ = "ingredients"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)       # Название (Вода)
    inci_name = Column(String(200), default="")      # INCI (Aqua)
    price_per_kg = Column(Float, default=0.0)        # Цена за 1 кг