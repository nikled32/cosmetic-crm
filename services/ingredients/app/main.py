from fastapi import FastAPI, Depends, APIRouter
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ingredients Service")
router = APIRouter(prefix="/api")  # <-- Добавили префикс

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/ingredients", response_model=list[schemas.IngredientOut])
def list_ingredients(db: Session = Depends(get_db)):
    return crud.get_ingredients(db)

@router.post("/ingredients", response_model=schemas.IngredientOut, status_code=201)
def create_ingredient(data: schemas.IngredientCreate, db: Session = Depends(get_db)):
    return crud.create_ingredient(db, data)

# Эндпоинт для калькулятора (вызывается из другого микросервиса)
@router.post("/by-ids", response_model=list[schemas.IngredientOut])
def get_by_ids(ids: list[int], db: Session = Depends(get_db)):
    if not ids:
        return []
    return crud.get_ingredients_by_ids(db, ids)

# Подключаем роутер к приложению
app.include_router(router)