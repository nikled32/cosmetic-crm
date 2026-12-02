from sqlalchemy.orm import Session
from . import models, schemas

def create_ingredient(db: Session, data: schemas.IngredientCreate):
    obj = models.Ingredient(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def get_ingredients(db: Session):
    return db.query(models.Ingredient).order_by(models.Ingredient.name).all()

# Этот метод нужен калькулятору (чтобы не делать 10 запросов за 10 ингредиентов)
def get_ingredients_by_ids(db: Session, ids: list[int]):
    return db.query(models.Ingredient).filter(models.Ingredient.id.in_(ids)).all()