from pydantic import BaseModel, ConfigDict

class IngredientCreate(BaseModel):
    name: str
    inci_name: str = ""
    price_per_kg: float = 0.0

class IngredientOut(IngredientCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)